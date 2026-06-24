---
name: log-analyzer
description: Analyze application and infrastructure logs to identify errors, warnings, performance issues, and recurring patterns.
user-invocable: true
argument-hint: Optional log file path
---

# Log Analyzer

Use this skill when reviewing application, service, API, container, or infrastructure logs.

## Objectives

- Detect errors and warnings
- Identify recurring failures
- Highlight timeout, authentication, database, and network issues
- Summarize the most important findings
- Suggest practical troubleshooting steps

## Workflow

1. Inspect the provided log file or log snippet.
2. Identify the log format and source.
3. Count errors, warnings, and informational entries.
4. Group repeated messages.
5. Highlight critical issues first.
6. Provide clear recommendations.

## Things to look for

- `ERROR`
- `WARN`
- `timeout`
- `connection refused`
- `authentication failed`
- `database unavailable`
- HTTP `4xx` and `5xx` responses
- Repeated retries
- Slow response times

## Output Format

```markdown
# Log Analysis Report

## Summary

Brief summary of the log health.

## Critical Issues

- List critical issues.

## Warnings

- List warnings.

## Recurring Patterns

- List repeated messages or repeated failures.

## Recommendations

- List recommended next steps.

## Final Assessment

Healthy / Needs attention / Critical