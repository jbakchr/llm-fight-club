# LLM Fight Club

## Rule #1

Do not talk about LLM Fight Club.

## Rule #2

Do not talk about LLM Fight Club.

## Rule #3

If Yoda starts promising infinite puppies and Darth Vader starts accusing your toaster of treason, the debate continues.

---

## What is this?

LLM Fight Club is a deeply serious scientific experiment.

By "deeply serious scientific experiment" I mean:

- Give two LLMs different personalities
- Give them opposing viewpoints
- Let them argue
- Observe the chaos

The original idea was:

**Yoda (Pro AI)**

> "Helpful to humanity, AI will be."

vs

**Darth Vader (Anti AI)**

> "Your faith in machine intelligence is misplaced."

But the project is designed so that any collection of ridiculous personas can be forced into a debate.

Examples include:

- Yoda vs Darth Vader
- Optimist vs Pessimist
- Pirate vs Ninja
- Gandalf vs Saruman
- Cat vs Dog
- Robot vs Human
- Coffee vs Tea

The possibilities are endless.

The usefulness is questionable.

---

## Why?

Because I wondered:

> What would happen if two AI systems were instructed to argue about AI?

The answer is usually one of:

- Surprisingly insightful discussion
- Complete nonsense
- Unexpected philosophical questions
- Escalation into absurdity

Sometimes all four at once.

---

## Example

**Topic:** Will AI improve humanity?

### Round 1

**Yoda**

> Assist doctors, AI might.

**Vader**

> It may also replace many jobs.

### Round 5

**Yoda**

> End all disease, AI shall. Infinite puppies for everyone, it will create.

**Vader**

> The toaster uprising has already begun. Your microwave plots against you.

---

## Requirements

To participate in LLM Fight Club, you will need:

- Python 3.12+
- uv
- Ollama
- At least one local AI model

Recommended model:

```bash
ollama pull llama3.2
```

Other models may also work, although their ability to generate nonsense may vary.

---

### Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/llm-fight-club.git
cd llm-fight-club
```

Install dependencies:

```bash
uv sync
```

Start Ollama:

```bash
ollama serve
```

---

### Running LLM Fight Club

Once Ollama is running and a model has been downloaded:

```bash
python main.py
```

You should witness something resembling:

```text
Yoda:
Harmony for all, AI will bring.

Vader:
A utopia of servitude, it will create.
```

The debate transcript will automatically be saved in:

```text
debates/
```

for future scientific analysis.

---

### Creating New Fighters

Create a new persona in the `personas/` directory:

```text
personas/
├── yoda.txt
├── vader.txt
├── pirate.txt
└── doom-prophet.txt
```

Then update the debate configuration to select your chosen combatants.

Examples of entirely reasonable matchups:

- Gandalf vs Saruman
- Pirate vs Ninja
- Optimist vs Pessimist
- Human vs Toaster

---

### Troubleshooting

If no debate is generated:

```text
Is Ollama running?
```

If the debate makes no sense:

```text
LLM Fight Club is functioning correctly.
```

---

## Features

- AI debates
- Character personas
- Multiple discussion rounds
- Unlimited bad arguments
- Dramatic overconfidence
- Questionable facts
- Unexpected comedy

---

## Non-Features

- Solving world hunger
- Replacing human experts
- Producing legally defensible conclusions
- Maintaining intellectual dignity

---

## Sample Outcomes

Outcomes may include:

- Yoda accidentally inventing Fully Automated Luxury Space Communism
- Darth Vader deciding every spreadsheet is the beginning of Skynet
- Both participants forgetting the original question
- The debate somehow becoming about ducks
- One side accidentally convincing itself

---

## Scientific Accuracy

None of the participants are:

- Researchers
- Economists
- Policy experts
- Engineers

They are merely language models trapped in an argument they did not ask for.

---

## Future Ideas

- More characters
- Debate judges
- Audience voting
- Fact-checking agents
- Tournament brackets
- Team battles
- Interventions from a concerned moderator

Example:

**Moderator**

> Could we please return to the original topic?

**Yoda**

> Relevant, the puppies are.

**Vader**

> They are agents of the machine.

---

## Final Disclaimer

The opinions expressed in these debates do not necessarily reflect reality.

In many cases they do not even reflect the previous message.

Use at your own risk.