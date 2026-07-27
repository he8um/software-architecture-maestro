# Capacity and Performance Architecture

## Load model

Capture average and peak requests, concurrency, read-write ratio, payloads, storage growth, network transfer, queue depth, processing time, cache hit rate, database connections, regional distribution, seasonality, and growth scenarios.

## Assumptions

Label all estimated values and provide ranges. Do not generate false precision. Separate current measured load from target planning load.

## Latency budget

Allocate end-to-end latency across client, network, gateway, services, database, external dependencies, queues, and retries. Include tail latency, not only averages.

## Scaling

Compare vertical, horizontal, partitioned, asynchronous, cached, and managed scaling. Identify stateful bottlenecks, coordination limits, hot keys, and downstream capacity.

## Validation

Define load, stress, soak, spike, failover, and recovery tests with pass criteria. Link scaling claims to evidence and observed bottlenecks.
