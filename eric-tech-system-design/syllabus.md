# Syllabus — System Design (English)

Source video: **"Give Me 16 Minutes, I'll Give You 1000+ Hours of System Design Knowledge"** by Eric Tech (youtube.com) — https://www.youtube.com/watch?v=v3yiCJl77U8

The 11 lessons follow the video's teaching order: the basic picture and the three design goals, why systems break and how to ship without breaking production, scale out not up, SQL or NoSQL, transactions, indexes, the storage engines underneath (LSM trees and B-trees), the right database for each job (search, time series, analytics), and how services talk to each other.

## Done

1. ✅ The one picture: basic request flow and the pieces you add (cache, search engine, message queue)
2. ✅ Three goals: reliable, scalable, maintainable
3. ✅ Why systems break: hardware, software, people, and the real-world design-call incidents
4. ✅ How to ship without breaking production: staging, gradual rollouts, fast rollbacks, monitoring
5. ✅ Scale out, not up: load balancer, read replicas, sharding, cache, and the three levels
6. ✅ SQL or NoSQL: the Anna example and the rule of thumb (count the joins)
7. ✅ Transactions: atomicity, consistency, isolation, durability
8. ✅ Indexes: the text file example, the tradeoff, index what you search by
9. ✅ Under the hood: LSM trees (Cassandra) and B-trees (Postgres, SQLite) plus the write-ahead log
10. ✅ The right database for the job: Elasticsearch, time series (InfluxDB), column-based (ClickHouse)
11. ✅ How services talk: monolith vs microservices, encoding (JSON, Protocol Buffers, Avro), backward compatibility, REST, gRPC, Kafka

## Planned: _None — every topic from the source video is covered by the lessons._
