---
title: Mark Aron Szulyovszky
intro: Engineer, quant and founder. My latest is [leader0](https://leader0.com), an open-source message broker without a leader.
now: Also building [Aperiodic](https://aperiodic.io), a real-time intelligence platform for crypto. Previously co-founded Drops, bootstrapped to 25 million users and sold to Kahoot in 2020.
---

## What's this?

It's a sort of personal (and public) wiki with random thoughts with various levels of quality and elaborateness.

It's my alternative to a blog: I always struggled with publishing "production-ready" blog posts vs the number of drafts I have. Some were too short for a standalone post. Some, I was too lazy to research in-depth. Nevertheless, chronological order is definitely inappropriate for most of the content of what I have here!

A wiki is my way to break this deadlock - to end up publishing more, and worry less about it.
It's here for your entertainment, and for me, for reference.


## Me

If we were to meet in person, I'd be more like: [what do you do?](mailto:mark.szulyovszky@gmail.com)

But fine, let me show you this graph approximately describing my life / career so far:

{{< mermaid >}}

stateDiagram-v2
  state "Hacking throughout my teenage years" as HackingThroughoutMyTeenageYears
  state "Professional online poker player" as ProfessionalOnlinePokerPlayer
  state "Behavioural sciences" as BehaviouralSciences
  state "Probabilistic thinking" as ProbabilisticThinking
  state "Co-founding Drops" as CoFoundingDrops
  state "Software engineering" as SoftwareEngineering
  state "Quant finance" as QuantFinance
  state "Unravel" as Unravel
  state "Aperiodic" as Aperiodic
  state "leader0" as Leader0

  [*] --> HackingThroughoutMyTeenageYears
  HackingThroughoutMyTeenageYears --> University
  HackingThroughoutMyTeenageYears --> ProfessionalOnlinePokerPlayer
  University --> Designer
  University --> BehaviouralSciences
  BehaviouralSciences --> University
  BehaviouralSciences --> Designer
  ProfessionalOnlinePokerPlayer --> Designer
  ProfessionalOnlinePokerPlayer --> ProbabilisticThinking
  ProfessionalOnlinePokerPlayer --> QuantFinance
  ProbabilisticThinking --> CoFoundingDrops
  ProbabilisticThinking --> QuantFinance
  CoFoundingDrops --> SoftwareEngineering
  Designer --> SoftwareEngineering
  Designer --> London
  London --> SoftwareEngineering
  Designer --> CoFoundingDrops
  CoFoundingDrops --> London
  HackingThroughoutMyTeenageYears --> SoftwareEngineering
  ProbabilisticThinking --> SoftwareEngineering
  SoftwareEngineering --> CTO
  CTO --> QuantFinance
  CTO --> Unravel
  CoFoundingDrops --> Exit
  Exit --> QuantFinance
  Exit --> Unravel
  QuantFinance --> Unravel
  Unravel --> Aperiodic
  Aperiodic --> Leader0
  SoftwareEngineering --> Leader0
  Leader0 --> [*]

  class CoFoundingDrops drops
  class Unravel unravel
  class Aperiodic aperiodic
  class Leader0 leader0
{{< /mermaid >}}

_(Ok, I hope you didn't expect a graph, and I surprised you!)_

I have a more formal intro I'll copy over from my Linkedin. I know it's a horrible place, but in my field, there's no other option. I mostly post on quant finance related content, no AI slop, but some promotion of our data products: [Add me there](https://www.linkedin.com/in/almostintuitive/)

*I'm a quant portfolio manager / researcher / engineer (ex-CTO, ex-poker pro) / exited entrepreneur. But unlike what the previous sentence, I consider myself actually low-key & humble.*
*[Unravel](https://unravel.finance) builds cross-sectional alpha factors and portfolios for digital assets. [Aperiodic](https://aperiodic.io) is a real time intelligence platform for crypto. [leader0](https://leader0.com) is the open-source leaderless message broker we first wrote to handle Aperiodic's own market data.*

*Previously, I co-founded Drops, the language learning app, where most of the time, I wore the CTO then CRO / data hat.
We sold it to Kahoot in 2020, after bootstrapping the company to 25 million users.
I developed and designed complex infrastructure, silly games and I have had the fortune to work with great people. If you ask me, functional programming should be considered a competitive advantage.*
