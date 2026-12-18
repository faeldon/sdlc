# Decisions

- [x] D1 (builder round 1, default): Leave the host's own transport settings in force during `hosts --fetch` (`core.sshCommand`, credential helpers, `remote.<name>.uploadpack`). Going ahead with that unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: leave them in force — a fetch over ssh or https reaches GitHub the way the person's own `git fetch` does; a command a host's git config names can still run during it
  - OPTION: override `uploadpack` to plain `git-upload-pack` and leave the rest — closes the local-path case; ssh and credentials still come from the host's config
  - OPTION: override all of them — nothing the host's config names runs, but most authenticated remotes stop being reachable
  - WHY: the intent's "runs no host hook or command" meant hooks and the host's own commands. Fetching from GitHub needs the person's ssh and credential setup, and these are the person's own settings for their own repos.
