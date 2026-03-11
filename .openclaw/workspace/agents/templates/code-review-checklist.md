# Code Review Checklist

## Review Basic Info

| Field | Value |
|-------|-------|
| Task ID | TASK-XXX |
| Code Author | |
| Reviewer | CodeReviewer |
| Review Date | |
| Review Round | Round X |

---

## Review Result

**Decision:** ⬜ PASS  /  ⬜ FAIL

**Reason:** [Brief explanation]

---

## 1. Code Quality

| Check Item | Status | Notes |
|------------|--------|-------|
| Clear naming (variables, functions, classes) | ⬜ Pass ⬜ Issue | |
| Single responsibility functions | ⬜ Pass ⬜ Issue | |
| Reasonable function length (<50 lines) | ⬜ Pass ⬜ Issue | |
| Appropriate code comments | ⬜ Pass ⬜ Issue | |
| No duplicate code (DRY) | ⬜ Pass ⬜ Issue | |
| Follows project standards | ⬜ Pass ⬜ Issue | |
| No dead/commented code | ⬜ Pass ⬜ Issue | |

### Issue Details
[Describe issues if any]

---

## 2. Security Review

| Check Item | Status | Notes |
|------------|--------|-------|
| No hardcoded keys/passwords | ⬜ Pass ⬜ Issue | |
| No SQL injection risks | ⬜ Pass ⬜ Issue | |
| No XSS risks | ⬜ Pass ⬜ Issue | |
| Complete input validation | ⬜ Pass ⬜ Issue | |
| Error messages don't leak sensitive info | ⬜ Pass ⬜ Issue | |
| Dependencies have no known vulnerabilities | ⬜ Pass ⬜ Issue | |
| File upload security | ⬜ Pass ⬜ Issue ⬜ N/A | |
| Authentication/authorization correct | ⬜ Pass ⬜ Issue | |

### Issue Details
[Describe issues if any. **Security issues must be fixed**]

---

## 3. Performance Review

| Check Item | Status | Notes |
|------------|--------|-------|
| No obvious N+1 queries | ⬜ Pass ⬜ Issue | |
| Reasonable loop complexity | ⬜ Pass ⬜ Issue | |
| No memory leak risks | ⬜ Pass ⬜ Issue | |
| Large data handling is reasonable | ⬜ Pass ⬜ Issue | |
| Appropriate async/concurrency handling | ⬜ Pass ⬜ Issue ⬜ N/A | |
| Reasonable cache usage | ⬜ Pass ⬜ Issue ⬜ N/A | |
| Database queries optimized | ⬜ Pass ⬜ Issue | |

### Issue Details
[Describe issues if any]

---

## 4. Test Coverage

| Check Item | Status | Notes |
|------------|--------|-------|
| Core features have unit tests | ⬜ Pass ⬜ Issue | |
| Edge cases have tests | ⬜ Pass ⬜ Issue | |
| Error handling has tests | ⬜ Pass ⬜ Issue | |
| Tests run and pass | ⬜ Pass ⬜ Issue | |
| Test coverage > X% | ⬜ Pass ⬜ Issue | |

### Issue Details
[Describe issues if any]

---

## 5. Documentation Completeness

| Check Item | Status | Notes |
|------------|--------|-------|
| README complete | ⬜ Pass ⬜ Issue | |
| Sufficient code comments | ⬜ Pass ⬜ Issue | |
| API documentation complete | ⬜ Pass ⬜ Issue ⬜ N/A | |
| Deployment instructions clear | ⬜ Pass ⬜ Issue | |

### Issue Details
[Describe issues if any]

---

## Issue Summary

### 🔴 Critical Issues (Must Fix)
1. [Issue description] - Location: [file:line] - Suggestion: [Fix suggestion]
2. ...

### 🟡 Medium Issues (Should Fix)
1. [Issue description] - Location: [file:line] - Suggestion: [Fix suggestion]
2. ...

### 🟢 Minor Issues (Optional Fix)
1. [Issue description] - Location: [file:line] - Suggestion: [Fix suggestion]
2. ...

---

## Code Strengths

[List code highlights, encourage the author]

- [Strength 1]
- [Strength 2]
- ...

---

## Review Summary

[Overall evaluation]

**Recommendation:**
- ⬜ Can proceed to user testing directly
- ⬜ Fix issues and resubmit for review
- ⬜ Needs major modifications

**Estimated Fix Time:** X hours

---

## Review Confirmation

- [ ] Author has read review comments
- [ ] Author confirms fix plan
- [ ] Re-review date:

---

*Template Version: 1.0*
*Created: 2026-03-09*
