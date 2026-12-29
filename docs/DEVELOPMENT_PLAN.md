# Development plan

1. Inspect and preserve the existing starter.
2. Establish the React/Vite frontend and Flask API structure.
3. Add hashed-password authentication and JWT-protected endpoints.
4. Add transaction persistence and dashboard aggregates.
5. Train a leakage-conscious model pipeline from anonymized data.
6. Connect model predictions to the API and UI.
7. Add automated tests, model evaluation and deployment hardening.

## Follow-up work before final submission

- Add pytest coverage for auth, validation, prediction and transaction access isolation.
- Add a dataset-row upload prediction flow with strict CSV schema validation and size limits.
- Add role-based admin permissions and account management.
- Add password reset using verified email delivery.
- Add real model-performance charts from `model_metrics.json`.
- Add CSV report export and alert acknowledgement workflow.
- Test the complete project on the target lab computer.
