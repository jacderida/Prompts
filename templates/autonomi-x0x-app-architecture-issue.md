# Template: architecture planning issue for an application on Autonomi and x0x

This is the shape of a planning issue that the `autonomi-x0x-app-architecture-grill` prompt carries
out. Use it when an application is to be built on the Autonomi storage network, the x0x network, or
both, and its architecture has not been decided yet.

Write the issue by copying the template below and filling it in. The issue goes in the `Planning`
project, is `hitl`, and has to stand on its own: the session that picks it up starts with none of the
conversation that produced it.

## How to fill it in

- **The application section** is the full description of the application. The session starts from
  it and does not ask for the description again, so describe everything the architecture depends
  on.
- **The scope can be a first version.** The application does not have to be mapped out in full. If
  the aim is a minimum viable product, describe that, and list the features planned for later
  separately, so the session can avoid choices that would block them without designing them.
- **The dimensions** are the aspects of the architecture to be decided. Every dimension stays in the
  issue, and each one says exactly one of these:
  - **Decided:** the decision, and why, or where it was made.
  - **Open:** the questions the session has to answer, and anything already known that bears on
    them.
  - **Not applicable:** why it does not apply to this application.

  The prompts under each dimension are reminders of what to consider. Replace them with the
  application's own content.
- **Inputs** lists everything the session should read before it starts. The reference material on
  Autonomi and x0x is the normal input. Add anything else that applies, such as research findings
  for this application.
- Keep statements about the stack to what the inputs support, and point to them rather than copying
  them in.

## The template

````markdown
**Prompt to use:** `autonomi-x0x-app-architecture-grill`

This is a planning issue. It is the starting point for a planning session, and that session starts
with none of the conversation that produced it.

## Background

Why the application is being built, for whom, and anything about the setting that shapes it, such as
a deadline.

## The application

What it does, who uses it, the data it holds, and the scale it has to handle.

If this is a first version, such as a minimum viable product, say so. Describe what is in it, and
list separately what is planned for later.

## Inputs

Read these before the session:

* `reference/autonomi/` and `reference/x0x/` in `autonomi-private/app-builder-context`.
* `findings/stack-gaps.md` in the same repository.
* <anything else, with where it is>

## Constraints and decisions already made

Numbered. Each one the session has to respect, with its reason. A decision the session may overturn
says so.

## Architecture dimensions

### Data and storage

What the application stores, which records change and how often, relations and queries, several
writers, history, and where each kind of data lives.

### Autonomi

What, if anything, is stored on Autonomi. Which SDK route reaches it, and from where. Who holds the
keys and the wallet, and who pays for writes.

### x0x

What part, if any, x0x plays: none, a peer on the server side, a daemon on each user's machine, or
another arrangement. Which capabilities the application would use.

### Language and runtime

The language of each component and why.

### Components and deployment

The pieces of the system, where each one runs, and how they talk to each other.

### Tenancy, identity and access

Whether the application serves one party or many, how they are kept apart, how people and agents are
identified, and how access is granted.

### Security and confidentiality

What must stay private, from whom, and how. Public data on the networks is readable by anyone.

### Performance and responsiveness

What the application needs to feel responsive, and how it gets there given the latencies of the
networks. State expectations as figures with a source.

### Clients and interfaces

How people and other programs use the application: web, command line, API, agents.

### Operating costs

What the application spends to run, including payments for network writes, who pays, and how it is
bounded.

### Repository and delivery

Where the code lives, whether the repository exists, and how the application is built and released.

## Out of scope

What this session should not decide.

## What the session should produce

* An architecture record: the application definition and a decision for every dimension, with the
  reasons.
* One planning issue for the implementation session.
* Any further issues the session finds necessary, such as research to settle a question that only
  measurement can answer, or a task to create the repository.
* Any additions to `findings/stack-gaps.md`.
````
