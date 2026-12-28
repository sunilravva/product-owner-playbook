# Technical product ownership prompts

## 1. API product brief

> Create an API product brief for [capability and consumers]. Cover user/consumer problem, use cases, value proposition, contract and versioning principles, authentication/authorisation, performance, reliability, error semantics, rate limits, observability, documentation, onboarding, support, lifecycle and deprecation. Separate product requirements from proposed implementation. Identify security and architecture decisions requiring specialist review.

## 2. Architecture decision review

> Review this architecture proposal [proposal] against product outcomes [outcomes] and constraints [constraints]. Assess options for scalability, resilience, latency, security, privacy, operability, cost, maintainability, integration and migration. Identify trade-offs and unanswered questions. Do not make unsupported claims about technology capabilities.

## 3. Non-functional requirements

> Derive measurable non-functional requirements for [product/service]. Consider availability, latency, throughput, recoverability, data retention, security, accessibility, observability, capacity and cost. For each, propose a measure, target placeholder, test/verification method and accountable specialist. Avoid arbitrary targets.

## 4. Technical debt decision

> Evaluate this technical debt [description]. Explain customer, business, delivery, security, reliability and operational impact. Compare remediation now, later or containment. Estimate only with supplied evidence; identify uncertainty and propose a decision brief.

## 5. API change impact

> Assess the impact of changing [API contract]. Identify consumers, compatibility, schema evolution, versioning, testing, rollout, monitoring, communication, migration and deprecation needs. Create a consumer impact matrix and flag unknown consumers or undocumented dependencies.

## 6. Buy/build/reuse

> Compare build, buy and reuse options for [capability]. Assess differentiation, time to value, total cost, integration, security, data handling, vendor risk, exit strategy, support and long-term ownership. State assumptions and propose due diligence.
