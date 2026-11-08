package com.clickhouse.kafka.connect.sink;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.clickhouse.kafka.connect.sink.db.InMemoryDBWriter;
import com.clickhouse.kafka.connect.sink.dlq.ErrorReporter;
import com.clickhouse.kafka.connect.sink.helper.SchemalessTestData;
import com.clickhouse.kafka.connect.sink.state.provider.InMemoryState;
import com.clickhouse.kafka.connect.util.jmx.SinkTaskStatistics;
import java.lang.management.ManagementFactory;
import java.lang.reflect.Field;
import java.util.Collection;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.function.IntSupplier;
import javax.management.MalformedObjectNameException;
import javax.management.ObjectName;
import org.apache.kafka.clients.consumer.OffsetAndMetadata;
import org.apache.kafka.common.TopicPartition;
import org.apache.kafka.connect.sink.SinkRecord;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.EnumSource;

/**
 * Pins what {@link ClickHouseSinkTask#stop()} does around the delivery strategy: the strategy stops first,
 * and the proxy task (the writer, the task MBean and the state provider) is stopped afterwards even when the
 * strategy's {@code stop()} throws. The task's private {@code proxySinkTask} and {@code deliveryStrategy}
 * fields are set by reflection, and the package-private {@link DeliveryStrategy} is implemented by a stub,
 * so the class needs no mocking library, no new production constructor and no Docker.
 *
 * <p>The class also pins {@link ClickHouseSinkTask#close(Collection)}: the delivery strategy's {@code close}
 * runs even when the proxy task's partition removal throws, and that exception reaches the caller. The case
 * where both steps throw is deliberately not pinned.
 */
class ClickHouseSinkTaskStopUnitTest {

    private static final String PROXY_SINK_TASK_FIELD = "proxySinkTask";
    private static final String DELIVERY_STRATEGY_FIELD = "deliveryStrategy";
    private static final String STATE_PROVIDER_FIELD = "stateProvider";
    private static final String AT_LEAST_ONCE_BUFFER_FIELD = "buffer";
    private static final String EXACTLY_ONCE_BUFFER_FIELD = "perPartitionBuffer";

    private static final String STRATEGY_STOP_FAILURE = "scripted strategy stop failure";
    private static final String WRITER_STOP_FAILURE = "scripted writer stop failure";
    private static final String STRATEGY_FAILS_CONNECTOR = "task-stop-strategy-fails";
    private static final String BOTH_FAIL_CONNECTOR = "task-stop-both-fail";
    private static final String NO_STRATEGY_CONNECTOR = "task-stop-no-strategy";
    private static final String SHIPPED_CONNECTOR = "task-stop-shipped";
    private static final String MBEAN_PRECONDITION_CONNECTOR = "task-stop-mbean-precondition";
    private static final String TOPIC = "task-stop-topic";
    private static final String SHIPPED_STRATEGY_NAME = "{displayName}[{index}] strategy={0}";

    private static final int PARTITION = 0;
    private static final int BUFFER_COUNT = 10;
    private static final long NO_FLUSH_TIME = 0L;
    private static final int BUFFERED_RECORDS = 3;
    private static final int ONE_CALL = 1;
    private static final ErrorReporter NO_ERROR_REPORTER = null;

    private static final String WRITER_STOPPED_ONCE = "the writer must have been stopped once";
    private static final String CLOSE_COUNT = "close count of the state provider";
    private static final String MBEAN_GONE = "the task MBean must be unregistered after stop";
    private static final String MBEAN_REGISTERED_BEFORE_STOP = "the task MBean must be registered before stop";
    private static final String STRATEGY_STOPPED_ONCE = "the delivery strategy must have been stopped once";
    private static final String STRATEGY_STOPS_FIRST = "the strategy must stop before the writer";
    private static final String STRATEGY_FAILURE_REACHES_CALLER = "the strategy's own failure must reach the caller";
    private static final String BUFFERED_BEFORE_STOP = "the records must be buffered before stop";
    private static final String NOTHING_INSERTED_BEFORE_STOP = "buffering must not insert before stop";
    private static final String BUFFER_DISCARDED = "stop must discard the buffered records";
    private static final String STOP_DOES_NOT_FLUSH = "stop must discard the buffered records, not insert them";

    private static final String REMOVAL_FAILURE = "scripted partition removal failure";
    private static final String STRATEGY_CLOSE_FAILURE = "scripted strategy close failure";
    private static final String REMOVAL_FAILS_CONNECTOR = "task-close-removal-fails";
    private static final String CLOSE_SHIPPED_CONNECTOR = "task-close-shipped";
    private static final String CLOSE_ORDER_CONNECTOR = "task-close-order";
    private static final String STRATEGY_CLOSE_FAILS_CONNECTOR = "task-close-strategy-fails";

    private static final String REMOVAL_FAILURE_REACHES_CALLER = "the partition removal's own failure must reach the caller";
    private static final String STRATEGY_CLOSED_ONCE = "the delivery strategy must have been closed once";
    private static final String SAME_PARTITIONS_CLOSED = "the strategy must be closed with the partitions the task was given";
    private static final String REMOVAL_RAN_ONCE = "the partition removal must have run once";
    private static final String REMOVAL_RUNS_FIRST = "the partition removal must run before the strategy close";
    private static final String BUFFERED_BEFORE_CLOSE = "the records must be buffered before close";
    private static final String NOTHING_INSERTED_BEFORE_CLOSE = "buffering must not insert before close";
    private static final String CLOSE_DROPS_BUFFERED = "close must drop the records buffered for the closed partition";
    private static final String CLOSE_DOES_NOT_FLUSH = "close must drop the buffered records, not insert them";
    private static final String STRATEGY_CLOSE_FAILURE_REACHES_CALLER = "the strategy close's own failure must reach the caller";

    private enum Shipped {
        DIRECT,
        AT_LEAST_ONCE_BUFFERED,
        EXACTLY_ONCE_BUFFERED
    }

    /** A strategy whose {@code stop()} fails, and which records how many writer stops had happened by then. */
    private static final class ThrowingStrategy implements DeliveryStrategy {

        private final IllegalStateException failure = new IllegalStateException(STRATEGY_STOP_FAILURE);
        private final IntSupplier writerStops;
        private int stopCalls = 0;
        private int writerStopsSeen = -1;

        ThrowingStrategy(IntSupplier writerStops) {
            this.writerStops = writerStops;
        }

        @Override
        public void put(Collection<SinkRecord> records) {}

        @Override
        public Map<TopicPartition, OffsetAndMetadata> preCommit(Map<TopicPartition, OffsetAndMetadata> currentOffsets) {
            return currentOffsets;
        }

        @Override
        public void close(Collection<TopicPartition> partitions) {}

        @Override
        public void stop() {
            stopCalls++;
            writerStopsSeen = writerStops.getAsInt();
            throw failure;
        }
    }

    private static final class CountingDBWriter extends InMemoryDBWriter {

        private int stopCalls = 0;
        private boolean failOnStop = false;

        @Override
        public void stop() {
            stopCalls++;
            if (failOnStop) {
                throw new IllegalArgumentException(WRITER_STOP_FAILURE);
            }
        }
    }

    /**
     * A strategy whose {@code close(partitions)} records its calls and the partitions it was given, and how many
     * partition removals had happened by then; it throws {@code closeFailure} when that field is set.
     */
    private static final class CountingCloseStrategy implements DeliveryStrategy {

        private final IntSupplier removals;
        private IllegalStateException closeFailure;
        private int closeCalls = 0;
        private int removalsSeen = -1;
        private Collection<TopicPartition> closedPartitions;

        CountingCloseStrategy(IntSupplier removals) {
            this.removals = removals;
        }

        @Override
        public void put(Collection<SinkRecord> records) {}

        @Override
        public Map<TopicPartition, OffsetAndMetadata> preCommit(Map<TopicPartition, OffsetAndMetadata> currentOffsets) {
            return currentOffsets;
        }

        @Override
        public void close(Collection<TopicPartition> partitions) {
            closeCalls++;
            closedPartitions = partitions;
            removalsSeen = removals.getAsInt();
            if (closeFailure != null) {
                throw closeFailure;
            }
        }

        @Override
        public void stop() {}
    }

    private static final class CountingStateProvider extends InMemoryState {

        private int closeCalls = 0;
        private int removeCalls = 0;
        private RuntimeException removeFailure;

        @Override
        public void close() {
            closeCalls++;
        }

        @Override
        public void onPartitionRemoved(Collection<TopicPartition> removedPartitions) {
            removeCalls++;
            if (removeFailure != null) {
                throw removeFailure;
            }
            super.onPartitionRemoved(removedPartitions);
        }
    }

    /** A started proxy task wrapped by a task whose two private fields are set the way {@code start()} sets them. */
    private static final class Harness implements AutoCloseable {

        private final CountingDBWriter writer = new CountingDBWriter();
        private final CountingStateProvider provider = new CountingStateProvider();
        private final ClickHouseSinkConfig config = new ClickHouseSinkConfig(new HashMap<>());
        private final ClickHouseSinkTask task = new ClickHouseSinkTask();
        private final ProxySinkTask proxy;
        private final SinkTaskStatistics statistics;

        Harness(String connectorName) {
            proxy = new ProxySinkTask(config, NO_ERROR_REPORTER, connectorName, writer);
            statistics = new SinkTaskStatistics(connectorName, proxy.getId());
            setField(proxy, STATE_PROVIDER_FIELD, provider);
            setField(task, PROXY_SINK_TASK_FIELD, proxy);
            proxy.start();
        }

        void useStrategy(DeliveryStrategy strategy) {
            setField(task, DELIVERY_STRATEGY_FIELD, strategy);
        }

        boolean mBeanRegistered() {
            try {
                return ManagementFactory.getPlatformMBeanServer().isRegistered(new ObjectName(statistics.getMBeanName()));
            } catch (MalformedObjectNameException e) {
                throw new IllegalStateException(e);
            }
        }

        void assertProxyStoppedOnce() {
            assertEquals(ONE_CALL, writer.stopCalls, WRITER_STOPPED_ONCE);
            assertEquals(ONE_CALL, provider.closeCalls, CLOSE_COUNT);
            assertFalse(mBeanRegistered(), MBEAN_GONE);
        }

        @Override
        public void close() {
            statistics.unregisterMBean();
        }
    }

    private static void setField(Object target, String name, Object value) {
        try {
            Field field = target.getClass().getDeclaredField(name);
            field.setAccessible(true);
            field.set(target, value);
        } catch (ReflectiveOperationException e) {
            throw new IllegalStateException(e);
        }
    }

    private static Object getField(Object target, String name) {
        try {
            Field field = target.getClass().getDeclaredField(name);
            field.setAccessible(true);
            return field.get(target);
        } catch (ReflectiveOperationException e) {
            throw new IllegalStateException(e);
        }
    }

    private static DeliveryStrategy shippedStrategy(Shipped shipped, Harness harness) {
        ChunkFlusher flusher = new ChunkFlusher(harness.proxy, harness.config, NO_ERROR_REPORTER);
        return switch (shipped) {
            case DIRECT -> new DirectDeliveryStrategy(harness.proxy, harness.config, flusher);
            case AT_LEAST_ONCE_BUFFERED -> new AtLeastOnceBufferStrategy(flusher, BUFFER_COUNT, NO_FLUSH_TIME);
            case EXACTLY_ONCE_BUFFERED -> new ExactlyOnceBufferStrategy(flusher, BUFFER_COUNT);
        };
    }

    private static int bufferedRecords(Shipped shipped, DeliveryStrategy strategy) {
        return switch (shipped) {
            case DIRECT -> 0;
            case AT_LEAST_ONCE_BUFFERED -> ((List<?>) getField(strategy, AT_LEAST_ONCE_BUFFER_FIELD)).size();
            case EXACTLY_ONCE_BUFFERED -> ((Map<?, ?>) getField(strategy, EXACTLY_ONCE_BUFFER_FIELD))
                    .values().stream().mapToInt(bucket -> ((Collection<?>) bucket).size()).sum();
        };
    }

    @Test
    void strategyStopFailureStillStopsTheProxyTask() {
        try (Harness harness = new Harness(STRATEGY_FAILS_CONNECTOR)) {
            ThrowingStrategy strategy = new ThrowingStrategy(() -> harness.writer.stopCalls);
            harness.useStrategy(strategy);
            RuntimeException thrown = assertThrows(RuntimeException.class, harness.task::stop);
            harness.assertProxyStoppedOnce();
            assertSame(strategy.failure, thrown, STRATEGY_FAILURE_REACHES_CALLER);
            assertEquals(ONE_CALL, strategy.stopCalls, STRATEGY_STOPPED_ONCE);
            assertEquals(0, strategy.writerStopsSeen, STRATEGY_STOPS_FIRST);
        }
    }

    @Test
    void bothStopsRunWhenTheStrategyAndTheProxyTaskThrow() {
        try (Harness harness = new Harness(BOTH_FAIL_CONNECTOR)) {
            harness.writer.failOnStop = true;
            ThrowingStrategy strategy = new ThrowingStrategy(() -> harness.writer.stopCalls);
            harness.useStrategy(strategy);
            assertThrows(RuntimeException.class, harness.task::stop);
            harness.assertProxyStoppedOnce();
            assertEquals(ONE_CALL, strategy.stopCalls, STRATEGY_STOPPED_ONCE);
        }
    }

    @Test
    void stopWithoutADeliveryStrategyStillStopsTheProxyTask() {
        try (Harness harness = new Harness(NO_STRATEGY_CONNECTOR)) {
            assertDoesNotThrow(harness.task::stop);
            harness.assertProxyStoppedOnce();
        }
    }

    @Test
    void theTaskMBeanIsRegisteredBeforeStopAndGoneAfter() {
        try (Harness harness = new Harness(MBEAN_PRECONDITION_CONNECTOR)) {
            assertTrue(harness.mBeanRegistered(), MBEAN_REGISTERED_BEFORE_STOP);
            assertDoesNotThrow(harness.task::stop);
            harness.assertProxyStoppedOnce();
        }
    }

    @ParameterizedTest(name = SHIPPED_STRATEGY_NAME)
    @EnumSource(Shipped.class)
    void stopReachesTheProxyTaskAfterEachShippedStrategy(Shipped shipped) {
        try (Harness harness = new Harness(SHIPPED_CONNECTOR + "-" + shipped)) {
            DeliveryStrategy strategy = shippedStrategy(shipped, harness);
            harness.useStrategy(strategy);
            if (shipped != Shipped.DIRECT) {
                strategy.put(SchemalessTestData.createPrimitiveTypes(TOPIC, PARTITION, BUFFERED_RECORDS));
                assertEquals(BUFFERED_RECORDS, bufferedRecords(shipped, strategy), BUFFERED_BEFORE_STOP);
                assertEquals(0L, harness.writer.recordsInserted(), NOTHING_INSERTED_BEFORE_STOP);
            }
            assertDoesNotThrow(harness.task::stop);
            harness.assertProxyStoppedOnce();
            assertEquals(0, bufferedRecords(shipped, strategy), BUFFER_DISCARDED);
            assertEquals(0L, harness.writer.recordsInserted(), STOP_DOES_NOT_FLUSH);
        }
    }

    @Test
    void proxyRemovalFailureStillClosesTheDeliveryStrategy() {
        List<TopicPartition> partitions = List.of(new TopicPartition(TOPIC, PARTITION));
        try (Harness harness = new Harness(REMOVAL_FAILS_CONNECTOR)) {
            IllegalStateException failure = new IllegalStateException(REMOVAL_FAILURE);
            harness.provider.removeFailure = failure;
            CountingCloseStrategy strategy = new CountingCloseStrategy(() -> harness.provider.removeCalls);
            harness.useStrategy(strategy);
            RuntimeException thrown = assertThrows(RuntimeException.class, () -> harness.task.close(partitions));
            assertSame(failure, thrown, REMOVAL_FAILURE_REACHES_CALLER);
            assertEquals(ONE_CALL, harness.provider.removeCalls, REMOVAL_RAN_ONCE);
            assertEquals(ONE_CALL, strategy.closeCalls, STRATEGY_CLOSED_ONCE);
            assertSame(partitions, strategy.closedPartitions, SAME_PARTITIONS_CLOSED);
        }
    }

    @ParameterizedTest(name = SHIPPED_STRATEGY_NAME)
    @EnumSource(Shipped.class)
    void proxyRemovalFailureStillDropsTheBufferedRecordsOfEachShippedStrategy(Shipped shipped) {
        List<TopicPartition> partitions = List.of(new TopicPartition(TOPIC, PARTITION));
        try (Harness harness = new Harness(CLOSE_SHIPPED_CONNECTOR + "-" + shipped)) {
            DeliveryStrategy strategy = shippedStrategy(shipped, harness);
            harness.useStrategy(strategy);
            if (shipped != Shipped.DIRECT) {
                strategy.put(SchemalessTestData.createPrimitiveTypes(TOPIC, PARTITION, BUFFERED_RECORDS));
                assertEquals(BUFFERED_RECORDS, bufferedRecords(shipped, strategy), BUFFERED_BEFORE_CLOSE);
                assertEquals(0L, harness.writer.recordsInserted(), NOTHING_INSERTED_BEFORE_CLOSE);
            }
            IllegalStateException failure = new IllegalStateException(REMOVAL_FAILURE);
            harness.provider.removeFailure = failure;
            RuntimeException thrown = assertThrows(RuntimeException.class, () -> harness.task.close(partitions));
            assertSame(failure, thrown, REMOVAL_FAILURE_REACHES_CALLER);
            assertEquals(0, bufferedRecords(shipped, strategy), CLOSE_DROPS_BUFFERED);
            assertEquals(0L, harness.writer.recordsInserted(), CLOSE_DOES_NOT_FLUSH);
        }
    }

    @Test
    void closeRunsThePartitionRemovalBeforeTheStrategyClose() {
        List<TopicPartition> partitions = List.of(new TopicPartition(TOPIC, PARTITION));
        try (Harness harness = new Harness(CLOSE_ORDER_CONNECTOR)) {
            CountingCloseStrategy strategy = new CountingCloseStrategy(() -> harness.provider.removeCalls);
            harness.useStrategy(strategy);
            assertDoesNotThrow(() -> harness.task.close(partitions));
            assertEquals(ONE_CALL, harness.provider.removeCalls, REMOVAL_RAN_ONCE);
            assertEquals(ONE_CALL, strategy.closeCalls, STRATEGY_CLOSED_ONCE);
            assertEquals(ONE_CALL, strategy.removalsSeen, REMOVAL_RUNS_FIRST);
            assertSame(partitions, strategy.closedPartitions, SAME_PARTITIONS_CLOSED);
        }
    }

    @Test
    void strategyCloseFailureReachesTheCallerAfterThePartitionRemoval() {
        List<TopicPartition> partitions = List.of(new TopicPartition(TOPIC, PARTITION));
        try (Harness harness = new Harness(STRATEGY_CLOSE_FAILS_CONNECTOR)) {
            CountingCloseStrategy strategy = new CountingCloseStrategy(() -> harness.provider.removeCalls);
            strategy.closeFailure = new IllegalStateException(STRATEGY_CLOSE_FAILURE);
            harness.useStrategy(strategy);
            RuntimeException thrown = assertThrows(RuntimeException.class, () -> harness.task.close(partitions));
            assertSame(strategy.closeFailure, thrown, STRATEGY_CLOSE_FAILURE_REACHES_CALLER);
            assertEquals(ONE_CALL, harness.provider.removeCalls, REMOVAL_RAN_ONCE);
            assertEquals(ONE_CALL, strategy.closeCalls, STRATEGY_CLOSED_ONCE);
        }
    }

    @Test
    void closeWithoutAStartedTaskDoesNotThrow() {
        List<TopicPartition> partitions = List.of(new TopicPartition(TOPIC, PARTITION));
        ClickHouseSinkTask task = new ClickHouseSinkTask();
        assertDoesNotThrow(() -> task.close(partitions));
    }
}
