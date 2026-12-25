## Overall

- ✓ Strong start: you nailed the two most fundamental frames — "system design is about data" and the three layers (data / diagram / failure).
- ✓ Your base component flow (User → App → DB → back) is correct, and you listed the right three add-ons in Q2.
- Main gaps: the advanced components are named but you couldn't explain what problem each one solves (Q5), and your writing task forgot search and the message queue entirely.
- Overall level: solid fundamentals for lesson 1, roughly 60–70% there. The next step is connecting each component to *why* it exists, not just that it exists.

<!-- group:q -->
## Question feedback

**1.** "System design is about data, its channel, creation, flow and storage."
→ **Model answer:** System design is fundamentally about data — its channel, flow, creation and storage, and the challenge of organizing and manipulating a lot of it. Examples from the video: ChatGPT ingests the internet, Facebook holds user data, banks hold balances.

- ✓ Correct definition — you captured all four aspects (channel, creation, flow, storage) in one sentence.
- Missing: the question asked for two video examples → give ChatGPT (ingesting the internet) and Facebook (holding user data). In interviews, grounding an abstract claim in a concrete example is what makes it land.

**2.** "the simplest component flow is User's action and data -> Application and then processing -> store what processed to Database and back again. As the system grows, you are adding caching, search database, message queue"
→ **Model answer:** User → App → DB → back (request goes out, response comes back). As it grows you add: caching (CDN/Redis), a search database (Elasticsearch), and a message queue (Kafka).

- ✓ The base flow is right and your add-on list matches the lesson exactly.
- Improvement: name the concrete tools alongside the categories → caching = CDN/Redis, search database = Elasticsearch, message queue = Kafka. Interviewers expect you to name a real tool per role, not just the category.
- Minor terminology: "store what processed" → "persist the processed result to the database". The standard phrasing is *persist*/*write* to the DB and *return the response*.

**3.** "They are data, diagram and failure"
→ **Model answer:** The three layers are data, diagram and failure — the frame for every interview round.

- ✓ Correct and complete. Nothing to add at this level.

**4.** "Because it is what a good system design should be looked like. The system design is mean for scaling and a good failure handling, so that the system can operate properly, without reinvent again."
→ **Model answer:** Because interviews reuse the same patterns: if you learn ~10 different problems, you have seen most of them. ~90% of any interview round is this base flow (data + diagram) plus scaling and failure handling on top — so mastering this frame means you can handle nearly every question without learning each problem from scratch.

- ✓ You touched on the reuse idea ("without reinvent again") — that's the core insight.
- Missing: the link between *~10 problems* and *most patterns* → the point isn't that good design "should look like" the base flow; it's that interview questions are drawn from a small pool of patterns, so one well-learned frame covers ~90% of rounds. That's the actual trade-off: depth on the frame beats breadth on exotic problems.
- Why it matters: this is the study strategy itself. If you believe this claim, you invest in the base flow + scaling + failure, not in memorizing hundreds of system diagrams.

**5.** "I don't know"
→ **Model answer:** Caching (CDN/Redis) serves repeated reads from memory instead of hitting the database on every request — solves high read latency and DB load. Search database (Elasticsearch) runs full-text and complex queries that a relational DB handles poorly — solves search-heavy read patterns. Message queue (Kafka) decouples producers from consumers and buffers bursts — solves spikes in traffic and slow, asynchronous work like fanout or indexing.

- Missing: everything. "I don't know" is honest but scores 0 — and in an interview, guessing with structure beats silence.
- Correction → say the three components you already listed in Q2 and attach one problem to each (see model answer). You were literally one sentence away: you had the names, you only lacked the "why".
- Trade-off angle: caching buys speed with the cost of stale data (cache invalidation); a queue buys resilience and smooth load with the cost of eventual (not immediate) processing. Naming a cost per component is what separates a junior from a strong candidate.

<!-- group:w -->
## Writing task feedback

Your sketch handles the happy path and — genuinely good — you added input validation (reject bad data and show the user a message), which many first drafts forget. Your cache placement is also on the right track: serving feed reads from a cache instead of re-querying the DB is exactly how feeds scale. But the task asked you to label where **all three** add-ons plug in, and two are missing: search and the message queue. Also, your only "failure handling" is bad input — that's validation, not failure handling. Failure handling means what happens when components fail: retries, dead-letter queues, DB replicas, cache-miss fallback.

Corrections, item by item:

- "the data is good / the data is bad" → say **validate the input**. Terminology precision matters: interviewers hear "validation" as a concrete responsibility, "good data" as vague.
- Missing search → a "post to feed" feature should index each post into **Elasticsearch** so users can search the feed's content. It plugs in on the write path as a consumer, not synchronously inside the request.
- Missing the queue → writing the post and fanning it out (to followers' feeds, to the search index, to notifications) should be decoupled with a **message queue (Kafka)**: the request returns fast, the fanout happens asynchronously. Trade-off: you accept **eventual consistency** — a follower may not see the post instantly — in exchange for keeping the write latency low and absorbing traffic spikes.
- "Feed ... save the post in caching, for next time no need to request for the same post from DB" → right idea, imprecise wording. Say: the **read path** checks the **cache (Redis/CDN)** first; on a cache miss it reads the DB and fills the cache with a **TTL**. "Caching" is the process; Redis/CDN is the component.
- "return what was processed to App" → the base flow is User → **API** → App → DB → back to the user. Naming the API boundary explicitly is part of the checklist you were given.

### Model solution

> 1. **Write path:** User → API (load balancer) → App. App validates the post; invalid input → reject with 4xx and an error message. Valid post → App writes to the **DB** and publishes a "post created" event to the **message queue (Kafka)**.
> 2. **Async fanout:** Consumers of the queue (a) push the post into followers' feed stores, (b) index it in **Elasticsearch** for search, (c) send notifications. If a consumer fails, the queue retries / dead-letters the event.
> 3. **Read path:** User requests the feed → App checks the **cache (Redis/CDN)** → hit: return immediately; miss: read from the DB, fill the cache with a **TTL** so stale data eventually expires.
> 4. **Failure handling:** queue retries + dead-letter queue, DB replicas for read availability, cache-miss fallback to DB, rate limiting on the write API to protect the system from floods.

### Coverage matrix

| Requirement / concept | Covered? | Note |
| --- | --- | --- |
| Base flow User → API → App → DB → back | partial | Flow present, but no explicit API boundary or return-to-user step named |
| Cache named | ✓ covered | Placed on the feed read path — right instinct; add TTL and the cache-miss fallback |
| Search named | missing | Elasticsearch on the async write path, not synchronous in the request |
| Queue named | missing | Kafka decouples write from fanout; enables eventual consistency and spike buffering |
| Failure handling mentioned | partial | Only input validation — that's validation, not failure handling (retries, dead-letter, replicas) |

## Review before the next lesson

Before lesson 2, re-learn Q5 by heart — for each of cache, search database and message queue, be able to say the tool (Redis/CDN, Elasticsearch, Kafka), the problem it solves, and one trade-off. Then redo the writing task with the queue and search index plugged in; that single redraw is what will make the base flow stick.
