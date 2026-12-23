# Copilot session status

The repo hook file initializes a small per-session status record and stores a short display title from the first submitted prompt. The custom status line prefers Copilot's real `session_name`; when none is set, it displays that first-prompt title as a suggestion. Use `/rename` to save a real Copilot session name.

Copilot's `statusLine` setting cannot be set in repository settings, so it must be configured in `~/.copilot/settings.json`. The current local command is:

```sh
python3 "$HOME/Downloads/work/repos/copilot-setup/.github/scripts/copilot-statusline.py"
```

Update the personal setting if this repository moves. Beside its name, the status line shows the latest model request's input-token count and the sum of input plus output tokens across this session's recorded model requests. The across-calls total includes cached input and repeated prompt history across model calls; it is not the number of unique tokens in the conversation. Cache counts should not be added again. These are session-local values, not account-wide totals. The separate built-in footer indicator shows session AI credits, and the quota indicator shows account plan usage. Use `/context` for the current context breakdown and `/usage` for detailed session and account-plan usage statistics. The CLI does not document the `cost` field's currency, so this value is intentionally not labeled as dollars.
