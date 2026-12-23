# hermes-team-sandbox

Sandbox for the Hermes agent team's trunk-based development workflow
(see https://trunkbaseddevelopment.com/).

## How changes reach trunk (`main`)

1. Work happens on a **short-lived branch** (hours, at most a day or two), named
   `<agent>/<short-topic>`, e.g. `builder/add-greeting`.
2. The agent opens a **pull request** into `main` and fills in the checklist.
3. The **`ci`** check (GitHub Actions) must pass: unit tests and byte-compile.
4. The owner (**@marcus-angeles**) reviews and **approves**. Agents cannot approve their own work.
5. The pull request is **squash-merged**; the branch is deleted. `main` stays releasable at all times.

Direct pushes, force pushes and deletion of `main` are blocked by the repository ruleset
`trunk-protection`.

## Run the tests locally

```sh
python -m unittest discover -s tests -v
```
