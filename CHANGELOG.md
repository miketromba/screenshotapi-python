# Changelog

## 1.1.0

- Waits 120 seconds for an answer instead of 60, as a screenshot can take up to 90. A timeout you set yourself stays as it is. If your platform stops your code sooner, set `timeout` below its limit.
- Errors also carry the API's own code (`api_code`), what to do about it (`fix`), and whether the same call may work later (`retryable`).

## 1.0.0

- First release.
