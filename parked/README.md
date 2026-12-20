# parked/ — agents and skills for later

Not loaded by Claude Code (only `.claude/agents/` and `.claude/skills/` are). The active team is
`harness` + `recon-agent` + `xss-agent`. To bring one back, move it home and add it to the harness routing table:

    mv parked/agents/auth-agent.md .claude/agents/
    mv parked/skills/auth-attacks  .claude/skills/        # the skills it lists in `skills:`

Then follow **`SPECIALIST_TEMPLATE.md`**: it adds the sections every active specialist must have (report library,
test plan, accounts, evidence format, HANDOFF block, untrusted-content rule) and the activation checklist
(download its disclosed reports, harness routing, knowledge library, eval labs, dashboard verbs).

| parked agent | its skills |
|---|---|
| auth-agent | auth-attacks, protocol-analysis |
| injection-agent | injection, protocol-analysis — RCE parts (cmdi, SSTI, deserialization) now live in rce-agent; restore it for SQL/NoSQL, XXE, LDAP, CRLF |
| logic-agent | business-logic |
| chain-agent | chaining |
| exploit-agent | (old generalist, replaced by the class agents above) |
