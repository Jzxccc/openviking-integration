# Detailed Collaboration Workflow

## Phase 1: Requirement Reception

```
User → Orchestrator
```

**Orchestrator Actions:**
1. Parse user requirement
2. Assess complexity (simple/medium/complex)
3. Create task ticket
4. Assign to ProductManager

**Output:** Task ticket (includes raw requirement, priority, expected delivery time)

---

## Phase 2: Requirements Analysis

```
Orchestrator → ProductManager
```

**ProductManager Actions:**
1. Analyze requirement completeness
2. Identify ambiguities (need to ask user)
3. Write PRD
4. Break down into user stories
5. Assign to Engineer

**Output:** PRD document + user story list

---

## Phase 3: Development Implementation

```
ProductManager → Engineer
```

**Engineer Actions:**
1. Read PRD, confirm technical feasibility
2. Design technical solution
3. Write code
4. Self-test
5. Submit for review

**Output:** Code + technical documentation + self-test report

---

## Phase 4: Code Review

```
Engineer → CodeReviewer
```

**CodeReviewer Actions:**
1. Code quality check (standards, readability)
2. Security check (vulnerabilities, sensitive info)
3. Performance check (complexity, resource usage)
4. Test coverage check

**Decision:**
- ✅ PASS → Forward to UserProxy
- ❌ FAIL → Return to Engineer (with issue list)

**Output:** Review report + PASS/FAIL decision

---

## Phase 5: User Testing

```
CodeReviewer (PASS) → UserProxy
```

**UserProxy Actions:**
1. Simulate real user scenarios
2. Test core function flows
3. Check usability (ease of use, error messages)
4. Collect experience issues

**Decision:**
- ✅ Good experience → Forward to Orchestrator for acceptance
- ⚠️ Experience issues → Return to ProductManager (requirement iteration)

**Output:** User test report + pass/iterate decision

---

## Phase 6: Iteration Loop

```
UserProxy → ProductManager (iteration trigger)
```

**Iteration Conditions:**
- UserProxy finds experience issues
- Feature doesn't match expectations
- Missing key features

**Iteration Flow:**
1. UserProxy submits feedback report
2. ProductManager updates PRD
3. Engineer modifies code
4. Re-review → Re-test
5. Maximum 3 iterations

---

## Phase 7: Final Delivery

```
UserProxy (PASS) → Orchestrator → User
```

**Orchestrator Actions:**
1. Aggregate all documents (PRD, code, review report, test report)
2. Final acceptance check
3. Deliver to user
4. Archive project

**Output:** Complete deliverables + project summary

---

## Exception Handling

| Exception Type | Handling |
|----------------|----------|
| Vague requirement | ProductManager → Orchestrator → Ask user |
| Technical infeasibility | Engineer → Orchestrator → Adjust solution |
| Review fails multiple times | Orchestrator intervenes, consider reducing scope or reassigning |
| Iterations exceed 3 | Orchestrator → User, confirm continue or deliver current version |
| Step timeout | Orchestrator expedite or reassign |

---

## State Machine

```
pending → in-progress → done
                      → blocked (needs coordination)
                      → failed (needs rework)
```

---

*Created: 2026-03-09*
