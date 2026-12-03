# Cloie Tea

## GitHub repository storage

Configure `.env` with a GitHub token and MongoDB connection:

```env
GITHUB_TOKEN=your_github_token
MONGODB_URI=mongodb://localhost:27017
MONGODB_DATABASE=cloie_tea
GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_google_api_key
```

`MONGODB_URI` defaults to the local MongoDB instance, and the database defaults
to `cloie_tea`. Repositories are stored in the `github_repositories` collection,
keyed by GitHub's repository ID so repeated collection runs update existing
records rather than duplicating them.

Start the API with `uvicorn main:app --reload` from this project directory.
Use `POST /github/repos/collect` to collect and store repositories. Remove one
stored repository with `DELETE /github/repos/{source_id}`.

Use `GET /todayfeed` to run the daily trend workflow against
`trending_digest.txt`. It summarizes the items with Gemini, generates the final
digest with Groq, and returns the digest and per-item summaries as JSON.