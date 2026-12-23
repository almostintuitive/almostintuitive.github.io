---
title: Mark Aron Szulyovszky
intro: Engineer, quant and founder. My latest is [leader0](https://leader0.com), an open-source message broker without a leader.
now: Also building [Aperiodic](https://aperiodic.io), a real-time intelligence platform for crypto. Previously co-founded Drops, bootstrapped to 25 million users and sold to Kahoot in 2020.
---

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

  click Unravel href "https://unravel.finance"
  click Aperiodic href "https://aperiodic.io"
  click Leader0 href "https://leader0.com"
{{< /mermaid >}}

_(Ok, I hope you didn't expect a graph, and I surprised you!)_

I have a more formal intro I'll copy over from my Linkedin. I know it's a horrible place, but in my field, there's no other option. I mostly post on quant finance related content, no AI slop, but some promotion of our data products: [Add me there](https://www.linkedin.com/in/almostintuitive/)

*I'm a co-founder, engineer, quant researcher, exited founder. Despite what that first sentence suggests, I consider myself fairly low-key and humble.*

*Most of my work sits at the intersection of distributed systems, streaming data, and quantitative research. At [Aperiodic](https://aperiodic.io), we've built a real-time data platform to ingest and process millions of messages per second.*

*Previously, I co-founded Drops, a language learning app we bootstrapped to 25 million users before selling to Kahoot! in 2020. Along the way, I wore the CTO, CRO, and data hats—designing the scalable infrastructure and data pipelines behind the product.*

*Over the years, I've built distributed infrastructure, streaming pipelines, and silly games, and had the good fortune to work with great people. If you ask me, functional programming should be considered a competitive advantage—especially when dealing with state, concurrency, and data at scale.*
