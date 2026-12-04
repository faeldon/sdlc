# Process

> This repo's answers to the process guide, which the skills read with this file
> (`docs.process.guide` in `sdlc.py config`). Each block here, a heading or a `- **lead**`
> bullet, stands in for the guide's block of the same heading path, or lead, when it holds text of
> its own, and is read after its parent's block there when the guide has none like it. A heading
> with nothing under it only places what follows. Copy any block of the guide here to change it
> for this repo; delete a prompt to keep what the guide says.

## The point of the process

### The failure it stops

<The failure this repo most needs to stop, in one sentence.>

<Two or three sentences on how that failure happens here, and why it can get past a quick look.>

## Tiers: the overhead control

### Always Tier 2, whatever the size of the diff

<Each change that is small in the diff and large in its effect here, as a `- **lead**` bullet
saying why.>

## Where a change is worked: one worktree per change

### What a worktree needs

<What a worktree needs to be usable here, and what `commands.worktree_setup` does about it.>

## Running the stages

### Stage 1 — Plan → `/sdlc:intent`

#### Push-backs at Stage 1

<Any push-back this repo makes at Stage 1, beyond "is this a solution in disguise".>

### Stage 4 — Test

#### The gate and the slow gate

<The two commands here, and what each covers.>

#### Checks only a person runs

<What can't run unattended here (paid runs, deploys, manual QA), and who runs each.>

### Stage 5 — Ship → `/sdlc:ship`

#### The path to users

<Anything between `main` and this repo's users besides the release loop, such as CI that deploys
on every push.>

### Stage 6 — Maintain → `/sdlc:health`

#### What the scans watch

<What the scans here watch for.>
