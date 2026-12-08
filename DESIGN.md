# DESIGN.md: Assignment 2A, the procurement audit planner


## Components

What are the pieces of your harness, and what kind of thing is each: a skill, a sub-agent,
a teammate, a script, a file, a human? For three of them, say why that kind and not
another. Why is the risk method a skill and not part of the risk-assessor's brief? Why is
the challenger a teammate and not a sub-agent?

**My answer (draft 1):**

1. extract-rules (reads the rulebook) -> This should be Skill as it has to read the rules from a document. extract-rules is the only skill that is run by ourself by typing /extract-rules
2. spend-analyst (the payment checker) -> It should be a sub-agent. mentioned the details below why it should be
3. findings-analyst (the history reader) -> this should also be a sub-agent as it needs to read multiple past auditor documents, so it could take time and consume lot of memory, if it is a sub-agent it can run in parallel with the payment-checker
4. risk-assessment (the scoring method) -> this should be a skill where the exact rules are defined about how to score a risk. If it was an agent it can improvise which we do not want and if it is a skill it will follow the exact scoring system defined.
5. risk-assessor (the risk rater) -> it is a sub-agent
6. audit-program (how to write the plan) -> skill which defines how a plan should be written 
7. planner -> it should be a teammate which reads the rules, history and risk rating to define the audit plan and interacts with the challenger, qa reviewer to identify any issues in the plan and re-write it.
8. challenger - > it should be a teammate that challenges any issues in the plan written by the planner.
9. qa-reviewer (the checker) -> It is a teammate that will review the plan and test it for its quality.
10. the main conversation that runs the team (the "lead") -> it is an AI, i.e. when we run it it runs the agent team i.e. it starts the planner challenger and checker, passes their messages along, and decides when the team is finished
11. the checking programs, like the quote checker and `check_trace.py -> its a script `
12. `outputs/` (where every result is saved) -> all the output from the sub-agents or the teammates should be stored here.
13. you, at the two approval points ->> human in the loop

Risk method as a skill: because A is an agent and it will be guessing the rating it would be better to write it in a skill as every time we rate a risk the score will be calculated in the same manner or same rule like score 1 for no risks and 5 for a payment shows a risk. also risk rating will be used by me as the approver or as rejecter of that risk based on the score

Challenger as a teammate: The Challenger needs to be a teammate as it needs to interact with the planner who creates the audit plan and sub-agents generally do not interact with each other they get their job, do it and hand back whatever was asked of

Payment checker as a sub-agent: payment checker is a sub-agent as it has to go through a list of payments that are done and also read the rules created by the rule extractor skill and go back and forth it can be time consuming if done in the main conversation and also will be quite messy, it is better to create a sub-agent and do its work and tests in its own separate space and hand back the summary file. and this can be done in parallel as well. Also if you add the payment checking in the main conversation it can consume more memory, if thousands of rows went in there it would fill up and start doing worse on everything else

## Responsibilities

For each component, what is it the ONLY one allowed to do? The interesting sentences are the
exclusions: which agent may run commands, which may only read summaries, which file each
one owns, which numbers no model may produce. Point at the tools lists you chose.

**My answer (draft 1):**

Challenger: the challenger's job is to question the plan written by the planner, if it starts running the script and looking at the raw data it can mess up everything and be time consuming. if challenger runs its own script it could give its own plan or risks which could be different from what the scripts generated and this can break the system

Spend-analyst: spend-analyst does it, it is safer for one sub-agent to do it so that if multiple components do it the output of the analysis will be different from each one of them

Each component writes only its own file: it is better that each component is only allowed to write its own output because if multiple components do that the output can be different by different components and the component reading the output file will be confused everytime and there will be no way to identify who wrote what and what is the mistake

Risk rater: the risk rater should be allowed to only read the summary files and should not be allowed to open the payments xls sheets it is because if it opens the payments it can mess with the numbers and cause the problem for the spend-analyst as the output of spend-analyst will be hampered

QA-reviewer: the qa-reviewer should say if any particular test has been failed, it should not soften any failure. this is because if any failure is there the planner can update the plan accordingly instead of just giving a warning that a particular plan could be changed. AS this could affect the audit plan and maybe go to the wrong issue

## Communication

How do the components talk: through files, through team messages, through the human?
Why files between the sub-agents and messages inside the team? What happens when a
component's input is missing or malformed, and who finds out?

**My answer (draft 1):**

Missing input: if the payment checker's file is missing or half written or missing the risk rater should not guess and carry on, it should instead stop it and report it, because the risk calculations could be incorrect in the scenario where risk rater continues

Files vs messages: sub-agents do not communicate between each other they do their work and handover the output. but team is by definition to work with each other so that they can communicate and update their work based on the testing issues identified

Through the human: The human in the loop writes to the file because it can be stored as a record rather than just typing which will never be stored

## State

What is stored, where, and who owns it? Which state is authoritative (`outputs/`, the
auditor's decisions), which is derived and could be rebuilt (the register, the pack), and
which must never be treated as evidence (agent memory)? What does a re-run after the gate
change, and what must it leave alone?

**My answer (draft 1):**

Rebuildable: If the outputs folder is accidentally deleted the rules, history and the payments files as we already have the files provided in the data folder

Only the human can put back: the auditor-comments.md cannot be re-written as it has been written by the human

Agent memory: the agent-memory should not hold numbers, supplier names or risk scores and never be used as evidence because when the memory is different with the inputs provided the input will be correct and the memory is then updated based on the input provided

## Trade-offs

Three or four decisions a reasonable engineer would have made differently, and what you
gave up. "The challenger cannot run Bash: it cannot verify a claim against the data itself,
so a challenge can only be as good as the summaries." Include at least one you are unsure about.

**My answer (draft 1):**

Challenger cannot see raw data: if the challenger does not look at the raw data then it is fully trusting only the planner to make the plan and only challenge based on the summary and the pack provided not based on the raw data

Stop on missing input: If the file is missing or broken the helper stops completely instead of guessing, we gain safety in this but in that case the full planning process needs to be restarted and the time consumption will be more and also the token utilization will be more for the same planning again

Payment checker and history reader in parallel (unsure): when payment checker and history reader run at the same time it saves time but there is a possibility it might update the output folder at the same time causing a deadlock

Approving the risks only once (unsure): the risks are always approved before the team starts creating the plan but if the qa or challenger points out any of the issues or errors in that case the risks cannot be updated, but we have all the risks listed down at the start

Challenger argues until every point is closed (unsure): if the challenger keeps arguing until every point is closed, it will give you correct planning but it will be time consuming
