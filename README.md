# Sarvam AI — Developer Onboarding Teardown

> An independent product user research case study exploring developer onboarding, API integration and activation on the Sarvam AI platform.

![Research](https://img.shields.io/badge/Research-Product%20User%20Research-blue)
![Python](https://img.shields.io/badge/Python-API%20Integration-3776AB)
![Status](https://img.shields.io/badge/Status-Completed-green)

## Project Overview

This self-initiated study evaluates Sarvam AI from the perspective of a first-time API developer, identifying usability friction from account creation to the first API request and proposing practical improvements to the developer experience.

## Research Objectives

- Identify friction across the developer onboarding journey.
- Evaluate API key generation, documentation and setup guidance.
- Understand potential barriers to developer activation and credit readiness.
- Translate qualitative findings into prioritised product recommendations.

## Research Methodology

- Exploratory product walkthrough and self-observation
- Interface review and developer journey mapping
- Python SDK integration testing and troubleshooting
- One assisted usability walkthrough and semi-structured interview
- Qualitative analysis and prioritisation based on task impact

## Research at a Glance

| Metric | Observation |
|---|---|
| Preliminary findings | 7 |
| Participant sessions | 1 assisted walkthrough and interview |
| Signup routes observed | 2 |
| Participant ease rating | 6/7 (with assistance) |
| Initial API blocker | HTTP 402 — insufficient credits |

## Developer Journey

```mermaid
flowchart TD
    A[Account creation] --> B[API key generation]
    B --> C[Developer dashboard]
    C --> D[Python SDK and environment setup]
    D --> E[First API request]
    E --> F[HTTP 402 - No credits available]
```

The initial request reached the API server but was blocked by unavailable credits. Activation is defined in this study as receiving the first successful API response.

## Key Findings

| ID | Finding | Priority |
|---|---|---|
| F01 | Account creation option could be more prominent | Low |
| F02 | Registration fields lack persistent labels | Low |
| F03 | Potentially redundant API key onboarding page | Medium |
| F04 | Manual setup and beginner documentation need greater visibility | Medium |
| F05 | Opportunity for contextual API key guidance | Low |
| F06 | Inconsistent credit availability across observed signup routes | High |
| F07 | Small API usage not visible in the Usage dashboard | Medium |

### Key Insight: Credit Readiness

Manual email signup showed no available credits even after email verification, while Google signup showed ₹100 in credits during a later review. The initial API request returned HTTP 402 (`insufficient_quota_error`).

This two-account comparison suggests a potential credit provisioning inconsistency. The underlying cause has not been established.

## Product Recommendations

| Priority | Recommendation | Expected Benefit |
|---|---|---|
| High | Ensure consistent credit allocation for eligible users | Fewer credit-related onboarding blockers |
| Medium | Consolidate onboarding steps and provide visible AI-assisted and manual setup options | Easier API integration |
| Medium | Improve visibility of recent API usage and costs | Better billing transparency |
| Low | Improve registration labels and contextual API key guidance | Reduced confusion |

These recommendations are proposed improvements, not implemented or validated outcomes.

## Proposed Onboarding Journey

```mermaid
flowchart TD
    A[Account creation] --> B[Unified dashboard]
    B --> C[Account readiness and credits]
    C --> D[Generate API key]
    D --> E[AI-assisted setup]
    D --> F[Manual setup]
    E --> G[First API request]
    F --> G
    G --> H[Target: First successful API response]
```

## Tools and Skills

**Technical:** Python, Sarvam AI SDK, REST API integration, environment configuration, Git and GitHub.

**Research:** Exploratory research, usability walkthrough, semi-structured interview, journey mapping, qualitative analysis, issue prioritisation and product recommendations.

## Repository Structure

```text
.
├── images/            # Research screenshots and supporting evidence
├── .gitignore         # Git exclusion rules
├── first_api_call.py  # Python API integration test
├── Case study PDF     # Full research findings and recommendations
└── README.md          # Project overview
```

## Full Case Study

The complete case study PDF is available in the root directory of this repository. It includes detailed observations, screenshots, participant feedback, technical findings and the proposed onboarding experience.

## Research Limitations

- The study includes one researcher walkthrough and one assisted participant session.
- The signup comparison involved two different accounts; the root cause of the credit difference remains unconfirmed.
- Task completion time and platform-wide conversion rates were not measured.
- The usage visibility observation may reflect rounding, filtering or reporting delays.
- Proposed design changes have not been implemented or tested.

## Conclusion

Sarvam AI offers a straightforward account creation and API key generation experience. Consistent credit readiness, beginner-friendly documentation and clearer setup choices could help developers progress towards their first successful API response.

---

**Author:** Pavithran Pillai  
BTech Computer Engineering — Data Analytics

*Independent, self-initiated research project. Not affiliated with or commissioned by Sarvam AI.*
