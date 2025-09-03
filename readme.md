---

## How to Use This Service

### 1. Build and Run with Docker Compose

```sh
docker compose up --build -d
```
The API will be available at `http://localhost:8001`.

### 2. API Endpoints

- **Add Consent**
   - `POST /consent`
   - Example:
      ```sh
      curl -X POST http://localhost:8001/consent \
         -H "Content-Type: application/json" \
         -d '{"user_id": "user1", "consent_given": true, "purpose": "analytics", "timestamp": "2025-09-03T12:00:00Z", "version": 1}'
      ```

- **Get All Consents**
   - `GET /consents`
   - Example:
      ```sh
      curl -X GET http://localhost:8001/consents
      ```

- **Get User Consents**
   - `GET /consent/{user_id}`
   - Example:
      ```sh
      curl -X GET http://localhost:8001/consent/user1
      ```

- **Revoke Consent**
   - `POST /consent/revoke?user_id=user1&purpose=analytics`
   - Example:
      ```sh
      curl -X POST "http://localhost:8001/consent/revoke?user_id=user1&purpose=analytics"
      ```

### 3. Run Tests

```sh
docker exec consent_api env PYTHONPATH=/app pytest app/test_main.py
```

---

## Bonus Challenges
- Dockerise the service for easy deployment
- Add Swagger/OpenAPI documentation
- Support consent versioning and history
- Implement analytics for consent status and changes
- Add role-based access control for consent management


---
**Tip:**
- Use [`uv`](https://github.com/uv-org/uv) for fast, modern Python virtual environments and dependency management.
- Define your dependencies in a `pyproject.toml` file for best practices and reproducibility.

**Build a robust, scalable, and secure consent management microservice!**
, and any oth