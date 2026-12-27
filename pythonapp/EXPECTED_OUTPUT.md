# Expected output (illustrative, not agent-generated)

After Claude Code follows `CLAUDE.md`, expect:

```text
docs/
  index.md
  api-reference.md
  review-report.md
```

## Example API reference excerpt

### Create a task

`POST /tasks`

Request body:

```json
{"title": "Write API docs", "completed": false}
```

Successful response: `201 Created`

```json
{"title": "Write API docs", "completed": false, "id": 1}
```

- `title`: required string, 1 to 100 characters.
- `completed`: optional Boolean; defaults to `false`.
- `id`: server-assigned integer.
- FastAPI request validation errors use HTTP 422.

### List tasks

`GET /tasks` returns an array. Before any tasks are created, it returns `[]`.

### Get a task

`GET /tasks/{task_id}` returns a task, or HTTP 404 with `{"detail":"Task not found"}` if the ID is absent.

## Limitations

Data is stored in memory and disappears when the application process restarts. No authentication, update, or delete functionality is implemented.

Actual generated wording and file contents will vary. The example `id` assumes a fresh application process.
