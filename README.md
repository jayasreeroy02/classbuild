# classbuild

## Gemini API key

The local `.env` file is ignored by Git so an API key can be kept out of commits.
Add your key after `GEMINI_API_KEY=` in `.env`. Do not put a real key in
`.env.example`, commit it, or share it in chat.

The repository does not contain application code yet. Once code is added, its
runtime may need a dotenv loader to read `.env`, or the key can be set as an
environment variable in the terminal used to run the application.
