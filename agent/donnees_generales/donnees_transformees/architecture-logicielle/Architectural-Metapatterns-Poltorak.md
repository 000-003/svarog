---
titre: Architectural-Metapatterns-Poltorak
categorie: architecture-logicielle
source: Architectural-Metapatterns-Poltorak.pdf
taille: 76455 Ko
Pages:           440
convertis_le: 2026-07-15 03:07:09
---

Architectural
     Metapatterns
   The Pattern Language
  of Software Architecture

               v 1.2 (05-2026)

        Denys Poltorak (author)
         Lars Noodén (editor)


Licensed under Creative Commons Attribution 4.0 International
You’ll find inside
●​ An atlas of system topologies.
●​ A compendium of architectural patterns.
●​ One of the largest and most cohesive pattern languages.
   Short table of contents
        About this book
        Metapatterns
        System topologies
Part 1. Foundations of software architecture
        Modules and complexity
        Forces, asynchronicity, and distribution
        Four kinds of software
        Arranging communication
Part 2. Basic metapatterns
        Monolith
        Shards
        Layers
        Services
        Pipeline
Part 3. Extension metapatterns
        Middleware
        Shared Repository
        Proxy
        Orchestrator
        Sandwich
Part 4. Fragmented metapatterns
        Layered Services
        Polyglot Persistence
        Backends for Frontends (BFF)
        Service-Oriented Architecture (SOA)
        Hierarchy
Part 5. Implementation metapatterns
        Plugins
        Hexagonal Architecture
        Microkernel
        Mesh
Part 6. Analytics
        Comparison of architectural patterns
        Ambiguous patterns
        Architecture and product life cycle
        Real-world inspirations for architectural patterns
        The heart of software architecture
Part 7. Appendices
        Appendix A. Acknowledgements.
        Appendix B. Books referenced.
        Appendix C. Copyright.
Appendix D. Disclaimer.
Appendix E. Evolutions of architectures.
Appendix F. Format of a metapattern.
Appendix G. Glossary.
Appendix H. History of changes.
Appendix I. Index of patterns.
   About this book
    When I was learning programming, there was Gang of Four. The book promised to teach
software design, and it did to an extent with the case study provided. However, the patterns
it described were merely random tools which had little in common. After several years,
having reinvented Hexagonal Architecture along the way, I learned about Pattern-Oriented
Software Architecture. The series had many more intriguing patterns, and promised to
provide a system of patterns or a pattern language, but failed to build an intuitive whole.
Then there were specialized books with Domain-Driven Design and Microservices patterns.
There was the Software Architecture Patterns primer by Mark Richards. Its simplicity felt
great, but it had only 5 architectural styles, while his next book, Fundamentals of Software
Architecture, dived too deeply into practical details and examples to be easily grasped.
    Now, having leisure thanks to the war, burnout, unemployment, and depression I have
had a chance to collect architectural patterns from multiple sources and build a taxonomy of
architectures. My goal was to write the very book I lacked in those early years: a shallow but
intuitive overview of all the software and systems architectures as used in practice, their
properties and relations. I hope that it will be of some help both to novice programmers as a
kind of a primer on the principles of high-level software design and to adept architects by
reminding them of the big picture outside of their areas of expertise.
    The book is mostly technology-agnostic. It does not answer practical questions like
“Which database should I use?” Instead it inclines towards the understanding of “When
should I use a shared database?” Any specific technologies are easy to google can be found
over the Internet somewhere in the Noosphere.

    This book started as a rather small project to prove that patterns can be intuitively
classified (These nightmarish creatures can be felled! They can be beaten!) but grew into a
multifaceted compendium of a hundred or so architectures and architectural patterns. It is
grounded in the idea that software and systems architecture evolves naturally, as opposed to
being scientifically planned. Thus, the architectures may exhibit fractal features, just like
those in biology – merely because the set of guidelines and forces remains the same for
most systems that range from low-end embedded devices to world-wide financial networks.
Moreover, in some cases we can see the same patterns applied to hardware design.
    The idea of unifying software and systems architecture is heretical. I am well aware of
that. Still, the industry is in the early stage of alchemy these days: the same things are sold
under multitudes of names, being remarketed or reinvented every decade. If this book
manages to provide rules of thumb, similar to those of biology (a bat is a mammal, thus it
should run on all four, while ostriches, as birds, must fly to Europe each spring), I will be
happy with that. Science makes progress funeral by funeral.

   The latest version of the book is available for free on GitHub and LeanPub, and can be
read online. As there is no one who has practiced all the known architectures, it will be full of
mistakes. I rely on your goodwill to correct them and improve the text. Critical reviews are
warmly welcome: please write an email or contact me on LinkedIn.
   Structure of the book
    The first chapter explains the main idea which makes this book different from others. The
second chapter outlines the scope of the book’s content. The following chapters in the first
part touch on several general topics that are referenced throughout the book.
    The next four parts iterate over metapatterns (clusters of closely related architectural
patterns), starting with the simplest one, namely Monolith, then heading towards more
complex systems that may be derived from Monolith by recursively dissecting it with
interfaces. Each chapter describes a group of related patterns that share benefits and
drawbacks, adds in a few references to books and websites, and summarizes the ways
those patterns can be transformed into other architectures. The format of these chapters is
described in Appendix F.
    The sixth part of the book is analytics – the fruits of the pattern classification explored in
the earlier parts.
    Finally, there are appendices. Appendix B is the list of the books referenced, Appendix E
contains detailed evolutions of patterns, and Appendix I is the index of the patterns found in
the book.


   Diagrams
     This book makes heavy use of diagrams to the extent that it can be treated as a kind of
visual novel. As it is mostly made of patterns, and no pattern is an island, it must not be read
sequentially – instead, the reader is advised to use the plentiful cross-links to open whatever
(if any) content found to be intriguing and check the corresponding diagram. If it gets your
attention, you may read the text below it. If you like the text, you may scroll up or down to
see if there are more funny diagrams nearby.
     The diagrams are NoUML (boxes and arrows) and most of them belong to one of the
following kinds:




   Components in the diagrams are colored according to the kind of code they contain:
   ●​ Use cases (application logic) are green.
   ●​ Business rules (domain logic) are blue.
   ●​ Generic code is white.
   ●​ The data is gray.
    There are also non-code (external) components:
    ●​ Users and clients resemble milk chocolate.
    ●​ Hardware and the operating system are steel-colored.
    Please refer to the following chapter for the system of coordinates used in the diagrams.


    Notation
    ●​ Pattern names are given in Title Case Italics and usually link to the pattern’s
       definition.
    ●​ The first mention of a term or a name of a pattern component is italicized.
    ●​ Quotes and puns are in full italics.
    ●​ Book references are [BRACKETED] and link to the list of the books in Appendix B.
    ●​ Supplementary explanations are grayed-out.
    Many patterns match terms of the common language – indeed, as a pattern is a
generalization of human experience, the more widespread a notion, the faster it is turned
into a pattern. Such general-use terms, e.g. layers, services or pipeline, are usually not
indicated in any way to preserve the overall readability.


    The architectural religions
    There are several schools of software architecture:
    1.​ The believers in SOLID.
    2.​ The followers of nine qualities, five views and as-many-as-one-gets certifications.
    3.​ The aspirants to the nameless way of patterns.

    In my opinion:
    1.​ SOLID is a silver bullet that tends to produce a DDD-layered kind of Hexagonal
        Architecture. It lacks the agility of pluralism found with evolutionary ecosystems.
    2.​ Architectural frameworks are overcomplicated thus hard to understand and inflexible.
    3.​ Patterns are like a kind of toolbox, the one which a mechanic is often seen carrying
        around. A skilled craftsman knows best uses of his tools, and can invent new
        instruments if something is missing in the standard toolset. However, the toolset’s
        size should be limited for the tools to be familiar to the practitioner and easily carried
        around.

There is a similarity between patterns and data structures. Even though you may know hundreds of specialized
data structures, most software can be easily built with vectors, lists, and hash tables alone. Something like a
prefix tree or skip list is a rare beast, but under certain circumstances it may save the day. In the same way,
business logic can be written without any use of patterns, but the resulting code will likely be hard to maintain,
and even its performance may suffer (see Spatial Partition and Unit of Work for patterns that drastically improve
performance).

    It is likely that those approaches are best used with systems of different sizes: SOLID is
aimed at stand-alone application design while the heavy frameworks and certifications suit
distributed enterprise architectures. In such a worldview patterns span everything in between
the two extremes.
Patterns of software architecture are abstract just like Plato’s Ideas or Forms in philosophy or classes in
object-oriented programming. There is only one instance of each given pattern, which is a general idea or a very
high-level blueprint for every implementation of the pattern ever seen in the code.


    What’s wrong with patterns
    Too much information is no information or, as they say, what is not remembered never
existed. There are literally thousands of patterns described for software and systems
architectures. Nobody knows them all and nobody cares to know them all (if you say you do,
you must have already read the Pattern Languages of Programs archives. Have you?
Neither have I). Hundreds of patterns are generated yearly in just the conferences alone, not
to mention the books and software engineering websites. Old patterns get rebranded or
forgotten and reinvented. This is especially true for the discrepancy between the pattern
names in software architecture and systems architecture. The new N-tier is just good old
Layers under the hood, isn’t it?
    This undermines the original ideas which brought in the patterns hype:
    1.​ Patterns as a ubiquitous language. Nowadays similar, if not identical, patterns bear
        different names, and some of them are too obscure to be ever heard of (see the
        PLoP archives).
    2.​ Patterns as a vessel for knowledge transfer. If an old pattern is reinvented or
        plagiarized, most of the old knowledge is lost. There is no continuity of experience.
    3.​ Pattern language as the ultimate architect’s tool. As patterns are re-invented, so are
        pattern languages. At best, we have domain-specific or architecture-limited (DDD,
        Microservices) systems of patterns. There is no single unified vision which pattern
        enthusiasts of old promised to provide.
    Have we been fooled?


    TLDR
   Compare Firewall and Response Cache. Both represent a system to its users and
implement generic aspects of the system’s behavior. Both are Proxies.
   Take Saga Execution Component and API Composer. Both are high-level services that
make a series of calls into an underlying system – they orchestrate it. Both are
Orchestrators.
   It’s that simple and stupid. We can classify architectural patterns.
   Metapatterns
   Is there a way to bring the patterns into order? They are way too many, some obscure,
others overly specialized.
   We can try. On a subset. And the subset should be:
   ●​ Important enough to matter for the majority of programmers.
   ●​ Small enough to fit in one’s memory or in a book.
   ●​ Complete enough to assure that we don’t miss anything crucial.
   Is there such a set? I believe so.


   Architectural patterns
   [POSA1] defines three categories of patterns:
   ●​ Architectural patterns which deal with the overall structure of a system and functions
      of its components.
   ●​ Design patterns which describe relations between objects.
   ●​ Idioms which provide abstractions on top of a given programming language.

    Architectural patterns are important by definition (Architecture is about the important
stuff. Whatever that is). Point 1 (importance) – checked.
    Any given system has an internal structure. When its developers talk about architectural
style [POSA1] or draw structural diagrams that usually boils down to a composition of two or
three well-known architectural patterns. Choosing architectural patterns as the subject of our
study lets us feed on a large body of books and articles that describe similar designs over
and over again. Moreover, as soon as a system no longer follows the latest fashions, it is
widely advertised as a novelty (or its designers are labeled as old-fashioned and
shortsighted), thus we may expect to have heard of nearly all of the architectures which are
used in practice. Point 3 (completeness) – we have more than enough examples to analyze.

   To organize a set of patterns we rely on the concept of design space.


   Design space
     Design space [POSA1, POSA5] is a model that allocates a dimension for each choice
made while architecting the system. Thus it contains all the possible ways for a system to be
designed. The only trouble – it is multidimensional, maybe infinite, and the dimensions will
differ from system to system.
     There is a workaround – we can use a projection from the design space into a 2- or
3-dimensional space which we are more comfortable with. However, projection causes a
loss of information. Counterintuitively, that is good for us – similar architectures that differ in
minor details become identical as soon as the dimensions they differ in disappear. If we
could only find 2 or 3 most important dimensions that apply equally well to each pattern in
the set that we want to research, that is architectural patterns, which cover all the known
system designs.
   Structure determines architecture
    Systems tend to have an internal structure. Those that don’t are derogatively called Big
Balls of Mud for their peculiar properties. Structure is all about components, their roles and
interactions. Many architectural styles, for example, Layers and Pipeline, are named after
their structures, while others, like Event-Driven Architecture, highlight some of its aspects,
hinting that it is the structure which determines principal properties of a system.
    I am not the first person to reach such a conclusion. Metapatterns – clusters of patterns
of similar structure – were defined shortly after the first collections of design patterns had
appeared but they never made a lasting impact on software engineering. I believe that the
approach was applied prematurely to analyze the [GoF] patterns, which make quite a
random and incomplete subset of design patterns, resulting in an overgeneralization. I intend
to plot structures of all the architectural patterns I encounter, group patterns of identical
structure together into metapatterns, draw relations between the metapatterns, and maybe
show how a system’s structure determines its properties. Quite an ambitious plan for a short
book, isn’t it?

   Our set of architectural patterns is still not known to be complete, is not small and,
moreover, the way structural diagrams are drawn differs from source to source – we cannot
compare them unless we make up a universal system of coordinates.


   The system of coordinates
    Inventing a generic coordinate system to fit any pattern’s representation, from Iterator to
Half-Sync/Half-Async, may be too hard, but we surely can find something for architectural
patterns, as all of them share the scope, namely the system as a whole. Which dimensions
an implementation of a system would usually be plotted along?
    1.​ Abstractness – there are high-level use cases and low-level details. A single highly
        abstract operation unrolls into many lower-level ones: Python scripts run on top of a
        C runtime and assembly drivers; orchestrators call API methods of services, which
        themselves run SQL queries towards their databases which are full of low-level
        computations and disk operations.
    2.​ Subdomain – any complex system manages multiple subdomains. An OS needs to
        deal with a variety of peripheral devices and protocols: a video card driver has very
        little resemblance to an HDD driver or to the TCP/IP stack. An enterprise has multiple
        departments, each operating a software that fits its needs.
    3.​ Sharding – if several instances of a module are deployed, and that fact is an integral
        part of the architecture, we should represent the multiple instances on our structural
        diagram.
    We’ll draw the abstractness axis vertically with higher-level components positioned
towards the upper side of the diagram, the subdomain axis horizontally, and sharding
diagonally. Here is an (arbitrary) example of such a diagram:
(A structural diagram for CQRS, adapted from Udi Dahan’s article, to introduce the notation)

Abstractness is usually inverse to the distance to the system’s clients. A graphical interface is highly abstract
with its intuitive windows, forms, and scrollbars, and it is the part of the software which the users interact with.
The opposite end of the system hosts device drivers which operate in cryptic bits and registers. Nevertheless, the
reality is more complex: to draw UI windows on the screen the software still needs help from graphic card drivers
deep inside the OS. Likewise, there are several layers of routing and proxies between a web page that you see in
your browser and the server-side logic which that page allows you to access. Even though those intermediate
layers are not highly abstract, we still draw them in the upper part of diagrams between a system and its clients
to keep the diagrams simple and stupid.


    Map and reduce
    Now that we have the generic coordinates which seem to fit any architectural pattern, we
can start mapping our set of architectural patterns into that coordinate system to reduce the
multidimensional design space down to the few dimensions of structural diagrams which we
were actually looking for. Then, after filtering out minor details, our hundred or so published
patterns should yield a score of topologies – clusters of geometrically equivalent diagrams –
just because there are very few simple systems that one can draw on a plane before
repeating oneself. Each topology will represent an architectural metapattern – a
generalization of architectural patterns of similar structure and function.
    Let’s return for a second to our requirements for classifying a set of patterns. The
importance (point 1) of architectural patterns was proved before. The reasonable size of the
resulting classification (point 2) is granted by the existence of only a few simple 2D or 3D
shapes (topologies). The completeness of the analysis (point 3) comes from, on one hand,
the geometrical approach which makes any blank spaces (possible geometries with no
known patterns) obvious, and on the other – from the large sample of architectural patterns
which we are classifying.
   Godspeed!


   An example of metapatterns
   Let’s consider the following structure:




   It features two (or more in real life) high-level modules that communicate with/via a
lower-level module. Which patterns does it match?
   ●​ Middleware – a software that provides means of communication between other
        components.
   ●​ Shared Database – a space for other components to store and exchange data.
   ●​ Model-View-Controller – a platform-agnostic business logic with customized means
        of input and output.




    My idea of grouping patterns by structure seems to have backfired – we got three distinct
patterns that have similar structural diagrams. The first two of them are related – both
implement indirect communication, and their distinction is fading as a Middleware may
feature a persistent storage for messages while a table in a Shared Database may be used
to orchestrate services. The third one is very different – primarily because the bulk of its
code, that is its business logic, resides in the lower layer, leaving the upper-level
components a minor role.
    Notwithstanding, each of the patterns we found is a part of a distinct cluster:
    ●​ Middleware is also known as (Message) Broker [POSA1, POSA4, EIP, MP] and is an
       integral part of Message Bus [EIP], Service Mesh [FSA], Event Mediator [FSA],
       Enterprise Service Bus [FSA], and Space-Based Architecture [SAP, FSA].
    ●​ Shared Database is a kind of Shared Repository [POSA4] (Shared Memory, Shared
       File System), and the foundation for Blackboard [POSA1, POSA4], Space-Based
       Architecture [SAP, FSA], and Service-Based Architecture [FSA].
    ●​ Model-View-Controller [POSA1, POSA4] is a special kind of Hexagonal Architecture
       (aka Ports and Adapters, Onion Architecture, and Clean Architecture) which itself is
      derived from Plugins [PEAA] (Addons, Plug-In Architecture [FSA], or the misnomer
      Microkernel Architecture [SAP, FSA]).
   Our touching on a single topology revealed a web of twenty or so pattern names that
spreads all around. With such a pace there is a hope of exploring the whole fabric which is
known as pattern language [GoF, POSA1, POSA2, POSA5].

   There are three lessons to learn:
   ●​ The distribution of business logic is a crucial aspect of topologies.
   ●​ Metapatterns are interrelated in multiple ways, forming a pattern language.
   ●​ Each metapattern includes several well-established patterns.


   What does that mean
    Chemistry has the periodic table. Biology has the tree of life. This book strives towards
building something of that kind for software and systems architecture. You can say “That
makes no sense! Chemistry and biology are empirical sciences while software architecture
isn’t!” Is it?
   System topologies
    In the previous chapter we started with architectural patterns and grouped them in
accordance with their structure and function into metapatterns. Now let’s traverse in the
opposite direction: from topology (the structure of a system) to the patterns which describe it.
We will draw and analyze a map of common system topologies and along the way outline
the scope of this book.


   Methodology
    We will rely on our finding that any system has a characteristic representation in the
abstractness-subdomain-sharding space. The amounts of a system’s partitioning along each
of the three dimensions can be used as its coordinates on a map of system topologies:
    ●​ Abstractness corresponds to the technical partitioning [FSA] – subdivision of a
        system into layers with different roles and technologies. Any use case will likely
        involve all the layers.
    ●​ Subdomain represents the domain partitioning [FSA] – segregation of a system into
        modules or services that encapsulate distinct parts of the business knowledge. A use
        case is often localized in one or two subdomains.
    ●​ Sharding is about running multiple instances (shards or replicas) of a component.




   From theory to practice
    Having a distribution of architectures in a 3D space sounds great, but how do we
represent it as human-readable media?
    There are at least the following issues:
    ●​ Many system topologies feature similar levels of segregation into layers and services,
       meaning that they belong to the same neighborhood on the map.
    ●​ It makes a difference whether a system’s business logic or its infrastructure is
       subdivided because business logic comprises the bulk of the code. Therefore we
       cannot estimate a system’s coordinates only from the number of layers or services it
       contains, which means that we are limited to something like “major layering” and
       “minor layering” instead of numeric values.
    ●​ Sharding of many architectures varies widely and is hard to represent on a flat
       drawing.
   As a result, the following adjustments were necessary to make the map of system
topologies comprehensible:
   ●​ Sharding is omitted, transforming 3D coordinates into a flat map. Yes, much
       information is lost, but too much information is no information. Now the map is easier
       to read.
   ●​ I took the liberty of shifting topologies from their real positions to resolve overlaps.
   ●​ Even worse, I moved some of the topologies around to group similar architectures.
   ●​ Exotic (e.g. Leaf-Spine Architecture) and duplicate (e.g. Microservices) topologies
       are omitted.


   The map of system topologies




   The map contains only basic architectures which are easy to apprehend and name. Any
complex system is very likely to be a combination of these simple topologies.

    I somewhat arbitrarily divided the map of system topologies into five partially overlapping
regions:
    ●​ Monolithic, where the bulk of the system is kept in a single component.
    ●​ Layered, with mostly technical partitioning and specialized components (drawn in one
        or two colors which correspond to different kinds of code).
    ●​ Services with domain partitioning, meaning that each of the main components
        includes several kinds of code.
    ●​ Fragmented systems built of many smaller parts.
    ●​ Plugins that usually have a cohesive core and external modular layers.
   This grouping allows us to study the topologies piecemeal without getting lost in their
numbers and features.


   Monolithic systems
    In the simplest cases a project is too small for any internal structure to be justified – you
can code it in a couple of hours without any preliminary design. In other cases the domain is
known to be so cohesive that you cannot find good module boundaries – any internal
interfaces result in much boilerplate code or degrade performance. Or there is no time left for
a thoughtful design!


   True Monoliths




   Few system topologies are truly monolithic with one kind of system components:
   ●​ Monolith keeps everything together in a single cohesive application which makes
      sense for small, one-off projects. A long-running Monolith may need to handle inputs
      and events, for which there are several options:
      ○​ Reactor uses a thread for each request and blocks on calls to the OS or other
         components. This is the simplest server-side implementation.
      ○​ Proactor relies on callbacks that all run in a single thread to achieve real-time
         latency and avoid locks. It is widely used in embedded programming.
      ○​ Half-Sync/Half-Async is an internally layered approach that allocates a coroutine
         or fiber to each task. It is more resource-efficient than Reactor but lacks the
         real-time responsiveness and flexibility of Proactor.
   ●​ Shards are multiple instances of a Monolith, each owning a slice of the system’s
      data. A client must know which shard to access either through storing its address or
      by querying an Ambassador Proxy library written by the team that deploys the
      shards. This is the architecture of choice when clients are independent from each
      other but the entire dataset is too large to fit in a single server.
●​ Replicas are instances of a Monolith with identical data used to achieve fault
   tolerance and high throughput. Any writes to one replica must be propagated to the
   other replicas:
   ○​ With semi-specialized replicas all write requests go to a single leader instance
       which publishes the changes for the other replicas, called followers, to apply to
       their datasets. Read requests usually go to the followers, and the more read
       traffic there is, the more followers are deployed.
   ○​ If all the replicas are identical, any of them can handle a write request and publish
       the update for the other replicas to apply. This scales write throughput but
       involves the chance of data conflicts when the same data record is
       simultaneously changed on multiple replicas. See Data Grid of Space-Based
       Architecture.
   Monoliths with auxiliary layers




  In other kinds of systems, common in server-side programming, some functionality
moves to a dedicated layer while the business logic remains monolithic:
  ●​ Monolith with a database relies on an external data storage component for
      persistence.
  ●​ Monolith with Polyglot Persistence uses specialized databases to improve
      performance.
  ●​ Monolith with Backends for Frontends employs a Proxy for each kind of client to
      address variations in the clients’ protocols and security.
  ●​ Managed Shards run behind a single Sharding Proxy which connects each system’s
      client to the shard that has that client’s data thus isolating the clients from the
      knowledge of the system’s internal composition.
  ●​ Peer-to-Peer Mesh interconnects multiple instances of an application, acting as a
      distributed Middleware.
   Monoliths with Plugins




   A monolithic core can be extended with disposable additions:
   ●​ Plugins allow for parts of the core’s workflow to be supplied by internal or external
      teams, customizing the experience of the system’s users without modifications to its
      main code.
   ●​ Model-View-Controller and related patterns provide a presentation layer that isolates
      the main code from dependencies on the UI framework or network protocol, thus
      minimizing the effort of porting the software to another platform.
   ●​ Hexagonal Architecture keeps the entire business logic self-sufficient by wrapping
      every dependency with a dedicated Adapter, which not only improves portability but
      also helps with testing and allows for changing vendors late in the development
      cycle.


   Underdeveloped Moduliths




    If a Monolith evolves for a long time, it will likely become segmented into subdomain
components, yielding a Modulith. As that process is not instantaneous, there are a couple of
transitional architectures:
    ●​ Monolith with libraries involves subdomain-specific third-party components which are
         called by its cohesive business logic.
    ●​ Modulith with shared code has the business logic largely separated into subdomain
         modules which still rely on a common codebase for shared functionality.
   Layered architectures
    Layering enables the use of specialized technologies and third-party components while
avoiding the risky subdivision of business logic. It also allows for parts of the system to differ
in their qualities, placement, and scalability. All of that makes layered architectures suitable
for full-featured, medium-sized projects run by one or two teams where both the speed of
development and supportability matter.


   Ordinary Layers




   Typical layered architectures include:
   ●​ Layers of various composition, for example:
      ○​ Entity-Control-Boundary which represent the domain model, use cases, and
           interface, respectively. This pattern originated in the age of complex desktop
           applications.
      ○​ Domain-Driven Design decomposition into presentation (interface), application
           (use cases), domain (business rules), and infrastructure (communication and
           persistence). It targets enterprise systems.
      ○​ Embedded systems with pairs of UI + HMI, SDK + HAL, and FW + HW
           implemented by distinct parties in the supply chain.
   ●​ Layers with Polyglot Persistence where the persistence layer involves multiple
      databases, usually chosen for their performance with specialized payloads.
   ●​ Layers with Backends for Frontends with a dedicated interface and/or application
      component for each kind of client when the clients differ in their protocols and/or
      workflows.
   ●​ Monolith with a database as a case of rudimentary layering of server-side systems.
Scaled Layers




Several layered architectures build around scalability:
●​ Three-Tier Architecture contains a frontend layer with an instance per system’s user,
   scaled backend, and non-scaled database. It exploits the physical distribution of the
   system to reap cost, performance, and security benefits.
●​ Scaled service runs multiple instances of a stateless application between a Load
   Balancer, which evenly distributes user requests among the instances, and a Shared
   Database. It is the default approach for scaling a server-side service.
●​ MapReduce or Scatter-Gather runs a coupled part of a calculation in a non-scaled
   layer while mutually independent parts are delegated to multiple worker shards.
●​ Managed Shards rely on a Sharding Proxy layer to connect a client to the appropriate
   shard. This removes the need for the client to know which shard contains its data.
●​ Peer-to-Peer Mesh builds a distributed Middleware layer that interconnects instances
   of a client application.
   Other layered systems




   Besides that, there are a few peculiar layered systems:
   ●​ Model-View-Presenter family of patterns features layered user interfaces which
      decouple the main system from a GUI or web framework with the goal of being able
      to easily switch to another framework version or vendor.
   ●​ Onion Architecture or Clean Architecture is a Hexagonal Architecture (see below)
      with a layered core structured along the ideas of Domain-Driven Design.
   ●​ Sandwich architectures are Layers with the domain logic layer split into subdomains.
      It is a pragmatic low effort approach to tackle complexity in quickly evolving projects
      that can afford several development teams. It also addresses data-centric domains.


   Plugins family
   Some architectures specialize in separating complex core logic from miscellaneous
details to make the core independent and reusable under changing conditions. In most
cases the core contains monolithic business logic but that may vary among patterns. This
family of topologies is prevalent in long-living or highly customizable products whose
codebases are too expensive to rewrite to address every trend or fad.
   Plugin Architecture




     Plugins are external components which supply predefined parts of a host component’s
workflow. They may be created by the company that makes the product, often for the sake of
selling several flavors with limited or specialized functionality. Or they may come from
external programmers, as codecs in video players or customizations for accounting software,
to extend the usefulness of a product without overburdening its core codebase.


   Separated Presentation




     Separated Presentation extracts the user or network interface functionality into a
dedicated layer which is often further subdivided. This makes the main codebase reusable in
different environments:
     ●​ The Model-View-Controller family of patterns has separate modules for
        platform-specific input and for output which is beneficial when there is no web or GUI
        framework that can provide a unified high-level user interface.
     ●​ The Model-View-Presenter family builds on top of a pre-existing platform-specific
        presentation layer. Most of these patterns add an intermediate Adapter between the
        platform-dependent code and the core application.
   Control patterns




   A couple of topologies originate with embedded or systems programming where it is
important to abstract the business logic from the hardware components which tend to quickly
go out of production and thus need to be replaced with incompatible models:
   ●​ Pedestal wraps each hardware component in a system with a dedicated driver to
       reduce the dependency of the business logic on hardware specifications thus
       allowing for the software to be reused with different hardware setups.
   ●​ Microkernel Architecture relies on an eponymous layer to mediate between resource
       consumers and resource producers which implement generic interfaces and thus are
       replaceable. This approach is surprisingly ubiquitous:
       ○​ Operating systems are the origin of Microkernel, with user space applications
            competing for system resources owned by the device drivers.
       ○​ Interpreters run user scripts in a sandbox and provide them access to installed
            libraries.
       ○​ Software frameworks follow a similar approach, building a Facade to grant user
            code a managed access to the framework’s internal components.
       ○​ Hypervisors, Virtualizers, and Distributed Runtimes abstract a guest operating
            system or applications from the platform they run on.
   Hexagonal Architecture




    A few architectures fully isolate business logic from its environment, resulting in great
portability, simpler automated testing and improved separation of concerns:
    ●​ Ports and Adapters (the original Hexagonal Architecture) inserts an Adapter into
        every communication pathway in or out of its business logic core but does not specify
        the structure of the core itself, which makes the pattern universally applicable.
    ●​ Onion Architecture or Clean Architecture structures the core in accordance with the
        rules of Domain-Driven Design, limiting the applicability of this topology to enterprise
        systems or complex backends.


   Cell




    Cell is a building block of huge systems that follow Domain-Oriented Microservice
Architecture or Cell-Based Architecture. It is a kind of Hexagonal Architecture with a modular
and often distributed core. The internals of a Cell are hidden behind a Cell Gateway which
implements the Cell’s public interface. Any outgoing communication, initiated from inside the
Cell, goes through its Adapters or through Plugins supplied by peer Cells.
   Services area
   Partitioning a system into modules or services which match its subdomains and
assigning the components to dedicated teams greatly reduces the cognitive load that the
programmers face as each person needs to comprehend only the service they work on.
Given that it is cognitive load that determines development speed, most large projects have
service-based topologies.
   However, full domain partitioning [FSA] is beneficial only when the system’s subdomains
are weakly coupled along every level of their functionality, which is why many real-world
topologies mix cohesive system-wide layers and decoupled subdomain services.


   Barebone services




   A few architectures are completely segmented into subdomains:
   ●​ Distributed Services or in-process Modules rely on mutual orchestration. They come
       in several kinds:
       ○​ Service-Based Architecture tends to employ single instances of services which
           cover entire subdomains. It is used for multi-team server-side projects with no
           special performance considerations.
       ○​ Modulith (Modular Monolith) runs subdomain-sized components in a single
           process, sacrificing fault tolerance for consistency and operational costs. This
           architecture fits smaller Internet businesses.
       ○​ Microservices with highly scalable sub-subdomain components implement high
           load and high budget systems with well-established domain knowledge but
           frequently changing business needs.
       ○​ Actors are asynchronous objects used for real-time tasks that range from
           embedded telephony to instant messengers to financial systems. Consider them
           if you benefit from modeling every user of your system as a lightweight
           independently acting entity.
●​ Three-Layered Services subdivide each service into the use cases, domain logic,
   and persistence layers, allowing for further specialization of staff and technologies.
●​ Pipeline is a choreographed system where each component implements a single
   stage of data or event processing:
   ○​ Pipes and Filters is a local and usually linear Pipeline that processes a data
       stream. It is the architecture of choice for systems with customizable workflows
       and polymorphic algorithms such as video capture or replay.
   ○​ Choreographed Event-Driven Architecture runs multiple branched Pipelines, each
       implementing a single use case, over a shared set of services. It is an easily
       extendable alternative to Microservices for domains with a few highly loaded yet
       simple scenarios.
   ○​ Data Mesh collects, transforms, and processes analytical data from a system of
       services.
●​ Two-Layered Services split each component of a Pipeline (usually a Choreographed
   Event-Driven Architecture) into domain logic and persistence layers, emphasizing the
   use of databases private to their services. Noticeably, the use case logic is present
   only through the connections between the services.
Services with extensions




Services become simpler when common aspects are extracted to a dedicated layer:
●​ Services with a Middleware rely on an external transport and deployment layer which
   is usually a framework available off-the-shelf:
   ○​ Service Mesh is a distributed Middleware for highly scalable systems.
     ○​ Message Bus interconnects services that use different communication
           technologies by translating between their protocols. It is useful in integration of
           legacy systems.
     ○​ Event Mediator drives communication in Event-Driven Architectures.
     ○​ Enterprise Service Bus is an orchestrating Middleware that unites several
           historically separate subsystems into an Enterprise Service-Oriented
           Architecture.
●​   Services with a Shared Repository share a data storage or exchange layer and are
     eligible to implement data-centric domains:
     ○​ Shared Database simplifies architectural design and makes data synchronization
           trivial (see Service-Based Architecture).
     ○​ Shared File System is among the simplest methods of organizing Pipelines for
           processing large volumes of data records.
     ○​ Shared Memory is the fastest method of data exchange especially suitable for
           low latency software.
     ○​ Data Grid is a highly scalable, distributed in-memory data store of Space-Based
           Architecture.
●​   Services with Polyglot Persistence employ several data stores, usually to improve
     performance by using each data store in the role it is optimized for.
●​   Services with a Gateway rely on a shared Proxy layer to handle communication with
     clients. Third-party Proxies reliably cover security and networking concerns with very
     little effort from the programmers’ side.
●​   In Orchestrated Services it is the use cases which are extracted into a system-wide
     layer. Such subdivision of business logic saves the day when there are many
     complex system-wide scenarios while the business rules are specific to particular
     subdomains.
●​   Services with an API Gateway implement public-API-related tasks – both protocol
     support and basic orchestration – in a single component which calls underlying
     services with the domain logic. This is a simplified architecture for ordinary
     server-side systems.
●​   Services with Backends for Frontends have a layer of client-specific components that
     encapsulate clients’ protocols and/or scenarios and are useful when a system serves
     drastically different kinds of clients.
   Hierarchies of services




    Services are building blocks for a couple of hierarchical architectures used in huge
projects:
    ●​ Cell-Based Architecture is a system of clusters of (often co-deployed) services called
        Cells. Recursive decomposition lowers the top-level system complexity and
        decouples the subdomains by making their interdependencies explicit.
    ●​ Hierarchical Middleware interconnects several subsystems of services which belong
        to different organizations or physical networks.
   Partially merged services




   There are systems in-between Services and Monolith or Layers:
   ●​ In Modulith with shared code the business logic is split into subdomains but still relies
      on a shared codebase. It is a transitional architecture often seen in growing projects
      that explore subdomain boundaries.
   ●​ In Sandwich only the domain logic layer, which is usually the largest part of the
      codebase, is segmented into subdomains. This is the most natural subdivision for
      many real-world systems, which inspires multiple architectures:
      ○​ Service-Based Architecture – the pragmatic approach to server-side development
          – often uses a Shared Database and an API Gateway.
      ○​ Space-Based Architecture provides unparalleled elasticity and scalability for
          data-centric domains with its replicated cache called Data Grid.
      ○​ Blackboard Architecture schedules specialized algorithms to solve ill-structured
          problems.
      ○​ Nanoservices are independently scalable functions that run in a cloud and share
          an (API) Gateway and a database.


   Fragmented patterns
    Finally, some architectures are subdivided into both layers of abstraction and
subdomains, resulting in topologies containing many small components. This happens when
interacting parts of a system vary in their qualities and technologies and thus should stay
separate, ordinary decomposition results in components too large for comfortable
development, or both.
Layers of services




A few topologies are made of layers, each of which is subdivided into services:
●​ In Services with Polyglot Persistence there are several specialized data stores with
    shared access. This topology may emerge from a performance optimization of
    Services with a Shared Repository.
●​ Services with Backends for Frontends employ a dedicated Proxy, Orchestrator, or
    API Gateway for each kind of client. This makes sense when the system's clients
    have very little in common.
●​ Service-Oriented Architecture features fragmented application, domain, and utility
    layers, with each component of a higher level calling multiple components from a
    layer below it. It enables code reuse, for better or worse, and has reasonably small
    services even in huge projects but suffers from slow development caused by
    extensive interdependencies between teams.


Layered services




More often than not, services are layered internally:
●​ Orchestrated Three-Layered Services distinguish between the application (use
   cases), domain (business rules), and persistence (database) layers.
●​ Choreographed Two-Layered Services contain only the domain and persistence
   layers because the application logic resides in the graph of connections between the
   services.
   Hierarchies




   Finally, there are hierarchical topologies with recursive partitioning:
   ●​ Top-Down Hierarchy is arguably the best way to implement a system that involves
      many kinds of somewhat related entities. It emerges in domains as diverse as
      compilers, industrial automation, graphical user interfaces, and online marketplaces.
   ●​ Hierarchical Middleware interconnects subsystems that differ in their communication
      protocols.
   ●​ Cell-Based Architecture splits every large subdomain service into a group of
      subservices encapsulated with a Cell Gateway. This keeps individual services small
      without spreading hundreds of them into the system level.


   Common motifs
   Every area of the topologies map highlights certain design principles:
   ●​ Small and simple systems may stay cohesive as Monoliths or Shards.
   ●​ Medium-sized software benefits from functional partitioning [FSA] into Layers.
   ●​ Long-lived projects become stabilized by extracting any volatile code into expendable
      modules. Different applications of this principle yield Plugins, Hexagonal Architecture,
      and Microkernel.
   ●​ Large software is decomposed into subdomains owned by dedicated teams. See
      Services and Pipeline.
   ●​ Huge systems require recursive decomposition as found in Service-Oriented
      Architecture and Hierarchy.

   Other motifs are harder to notice as they apply to both scaled layered systems and those
subdivided into services:
   ●​ There is often a managing layer that makes use of underlying components:
       ○​ A Proxy is an interface that receives and pre-processes client input, then
          forwards the resulting request to whatever is behind it.
       ○​ An Orchestrator is an application that implements complex use cases which turn
          a single event or client request into a chain of calls to the lower layer.
       ○​ Backends for Frontends segment a managing layer into client-specific services.
   ●​ A platform layer provides some functionality to other system components:
       ○​ A Middleware deploys and interconnects Services or Replicas.
       ○​ A Shared Repository stores the system’s data, offering consistency and
          persistence.
       ○​ Polyglot Persistence subdivides a Shared Repository layer.
   ●​ Sandwich wraps Services or Replicas with both managing and platform layers.
   ●​ A Mesh interconnects any components that use it.

   As we see, metapatterns emerge as archetypes shared among system topologies.


   Summary
    There are many system topologies with various degrees of segregation into layers and
subdomains. No single architecture is a silver bullet, each topology has its use depending on
the circumstances. The following chapters of this book explore archetypes shared among
topologies which are called metapatterns.
             Part 1. Foundations of software
                      architecture
    This part defines some ideas which are used throughout the book:
    ●​ Complexity and its relation to modules, coupling and cohesion.
    ●​ Forces (including non-functional requirements), their conflicts, and how those are
       resolved through asynchronous communication and distribution of system
       components.
    ●​ Different kinds of software systems: control, interactive, streaming, and
       computational.
    ●​ Communication paradigms: orchestration, choreography and shared data.
    Please feel free to skip (through) it as you probably know most of them quite well.


    Modules and complexity
This chapter is loosely based on A Philosophy of Software Design by John Ousterhout and my article.

     Any software system which we encounter is very likely to be too complex to comprehend
all at once – the human mind is incapable of discerning a large number of entities and their
relations [DDD]. It tends to simplify reality by building abstractions: as soon as we define the
many shiny pieces of metal, glass and rubber as a ‘car’ we can identify ‘highways’, ‘parking
spaces’ and ‘passengers’ – we live in a world of the abstractions which we create. In the
same way the software we write is built of services, processes, files, classes, procedures –
modules that conceal the swarm of bits and pieces which we are powerless against. Let’s
reflect on that.
   Concepts and complexity
    Any system is comprised of concepts – notions defined in terms of other concepts. For
example, if you are implementing a phonebook, you deal with first and last names, numbers,
sorting, and search, which one must always keep in mind for any phonebook-related
development task – just because requirements for the phonebook are described in terms of
those concepts and their relations.
    In code high-level concepts are embodied as services, modules, or directories while
lower-level concepts match to individual classes, API methods, or source files.
    Concepts are important because it is their quantity (or the number of the corresponding
classes and methods) that defines the complexity of a system – the cognitive load which
developers of the system face. If the programmers grasp the behavior of a component they
work on in detail they tend to become extremely productive and are often able to find simple
solutions for seemingly complex tasks. Otherwise the development is slow and requires
extensive testing because the programmers are unsure of how their changes affect the
system’s behavior.




                Figure 1: Complexity correlates with the number of entities.


   Modules, encapsulation and bounded context
    Let’s return to our example. As you implement the phonebook you find out that sorting
and search are way more complex than you originally thought. Once you prepare to enter
the international market you are in deep trouble. Some telephony providers send 7-digit
numbers, others use 10 digits, still others – 13 digits (with either “+” or “0” for the first
character). German has “ß” which is identical to “ss” while Japanese uses two alphabets
simultaneously. Once you start reading standards, implementing all the weird behavior and
responding to user complaints you feel that your phonebook implementation is drowning in
the unrelated logic of foreign alphabets’ special cases. You need encapsulation.
   Enter modules. A module wraps several concepts, effectively hiding them from external
users, and exposes a simplified view of its contents [DDD]. Introducing modules splits a
complex system into several, usually less complex, parts.




          Figure 2: Dividing a system into modules, bounded contexts highlighted.

   This diagram has several important points to note:
   ●​ Modules create new concepts for their public APIs.
   ●​ The API entry points add to the complexity of both the owner module and its clients.
   ●​ The total number of concepts in the system has increased (from 18 to 22) but the
      highest complexity in the system has dropped (from 18 to 15).

    Here we see how introducing modularity applies the divide and conquer approach to
lessen the cognitive load of working on any part of a system at the cost of a small increase in
the total amount of work to be done.
    In our phonebook example, the peculiarities (including case sensitivity) of the
locale-aware string comparison and alphabetical sorting of contact names would be better
kept behind a simple string comparison interface in order to relieve the programmer of the
phonebook engine of the complexity of supporting multiple languages.
    Modules represent bounded contexts [DDD] – areas of the knowledge about a system
that operate distinct sets of terms. In the case of phonebook the collation and case
sensitivity do not matter for the phonebook engine – they are defined only in the context of
language support. On the other hand, matching a contact by number is not defined in the
language support module – that term exists only in the phonebook engine. It is the
complexity of the current bounded context that a programmer struggles with.
   Apart from dividing the problem into simpler subproblems, modules open the path to a
few extra benefits:
   ●​ Code reuse. A well-written module that implements something generic may be used
       in multiple projects.
   ●​ Division of labor. Once a system is split into modules and each module is assigned
       one or more programmers, development is efficiently parallelized.
   ●​ High-level concepts. Some cases allow for merging several concepts of the original
       problem into higher-level aggregates, further reducing the complexity:




                 Figure 3: Merged two API concepts in the green module.

    For example, the original definition of a phonebook contained first name and last name.
Once we separate the language support into a dedicated module, we may find out that
various locales differ in the way they represent contacts: some (USA) use ‘first name + last
name’ while others (Japan) need ‘last name + first name’. If we want to abstract ourselves
from that detail, we should use a new concept of full name which conjoins first and last
names in a locale-specific way. Such a change actually simplifies some of the phonebook’s
representation logic and code as it replaces two concepts with one.


   Coupling and cohesion
    We need to learn a couple of new concepts in order to use modules efficiently:
    Coupling is a measure of the number (density) of connections between modules relative
to the modules’ sizes.
    Cohesion is a measure of the number (density) of connections inside a module relative to
the module’s size.
    The rule of thumb is to aim for low coupling and high cohesion, meaning that each
module should encapsulate a cluster of related (intensely interacting) concepts [DDD]. This
is how we have split the system in figures 2 and 3. Now let’s see what happens if we violate
the rules:




                     Figure 4: The upper modules are tightly coupled.

    Splitting a cohesive module (a cluster of concepts that interact with each other) yields
two strongly coupled modules. That’s what we wanted, except that each of the new modules
is nearly as complex as the original one. Meaning, that we now face two hard tasks instead
of one. Also, the system’s performance may be poor because communication between
modules is rarely optimal, and we’ve got too much of that.
                       Figure 5: The lower module has low cohesion.

    What happens if we put several clusters of concepts into the same module? Nothing too
evil if the clusters are small – the module acquires a higher complexity than each of its
constituents, but lower overall than their sum. In practice, multiple unrelated functions are
often gathered in a ‘utils’ or ‘tools’ file or directory to alleviate operational complexity.


   Development and operational complexity
    What we discussed above is structural or development complexity – the number of
concepts and rules inside a bounded context. However, we also need to understand
operations and components of the system as a whole, leading to operational or integration
complexity:
    ●​ Does this new requirement fit into an existing module or does it call for writing a
        dedicated one?
    ●​ Which libraries with known security vulnerabilities do we use?
    ●​ Is there any way to cut our cloud services cost?
    ●​ 1% of requests time out. Would you please investigate that?
    ●​ My team needs to implement this and that. Do we have something fit for reuse?
    ●​ What the **** is that global variable about?
    ●​ Do we really need this code in production?
    ●​ I need to change the behavior of that shared component a little bit. Any objections?
    When there are hundreds or thousands of modules deployed nobody knows the
answers. That’s similar to the case of one needing to do something in Linux: hundreds of
tools are pre-installed and thousands more are available as packages, but the only real way
forward is first searching the web for your needs, then trying two or three recipes from the
results to see which one fits your setup. Unfortunately, Google does not index your
company’s code.
   Composition of modules
    A module may encapsulate not only individual concepts, but even other modules. That is
not surprising as an OOP class is a kind of module – it also has public methods and private
members. Hiding a module inside another one removes it from the global scope, decreasing
the operational complexity of the system – now it is not the system’s architect but the
maintainer of the outer module who cares about the inner module. On one hand, that builds
a manageable hierarchy in both the organization and the code. On the other hand, code
reuse and many optimizations become nearly impossible as internal modules are hardly
known organization-wide:




                    Figure 6: Composition of modules prevents reuse.

    If the functionality of our internal module is needed by our clients, we have two bad
options to choose from:
   Forwarding and duplication




                    Figure 7: Forwarding the API of an internal module.

    We can add the API of a module which we encapsulate to our public API and forward its
calls to the internal module. However, that increases the complexity and lowers the cohesion
of our own module – now each client of our module is also exposed to the details of the
methods of the module which we have encapsulated whether they are used or not.
                          Figure 8: Duplicating an internal module.

   Another bad option is to let the clients that need a module which we encapsulate
duplicate it and own the copies as their own submodules. This relieves us of any shared
responsibility, lets us modify and misuse our internals in any way we like, but violates a
couple of rules of common sense.

     Both approaches, namely keeping all the modules in the global scope and encapsulating
utility modules through composition, found their place in history [FSA]. Service-Oriented
Architecture was based on the idea of reuse but fell prey to the complexity of its Enterprise
Service Bus which had to account for all the interactions (API methods) in the system. In
response, the Microservices approach turned the tide in the opposite direction: its
proponents disallowed sharing any resources or code between services to enforce their
decoupling.


   Summary
    Complexity is the number of concepts and their relations which one must remember to
work efficiently. A module hides some of the concepts from its users but creates new
concepts (its interface). Coupling is the measure of dependencies between the modules,
while cohesion is the same for the concepts inside a module. We prefer low coupling and
high cohesion to group related things together.
    Having too many modules causes trouble for the system’s maintainers. A module may
contain other modules. When a client wants to use a submodule, the wrapping module may
extend its interface to forward client’s requests to the submodule or the client may deploy a
copy of the submodule for its own use. Both approaches gave rise to prominent
architectures.
   Forces, asynchronicity, and distribution
    Many systems rely on asynchronous communication between their components or are
distributed over a network. Why is dividing a system into modules or classes then not
enough in real life?


   Requirements and forces
   Any software is built to meet a set of (explicit or implicit) requirements. As a bare
minimum, you as a programmer must have at least a vague vision of how your software is
expected to operate. At the most, business analysts bring you volumes of incomprehensible
documentation they wrote for the sole purpose of forcing you to practice Domain-Driven
Design [DDD].
   Some requirements are functional, others are non-functional.

     Functional requirements describe what the system must do: a night vision device must
be able to represent heat radiation as a video stream; a multiplayer game must create a
shared virtual world for users to interact with over a network; a tool for formatting floppies …
er, formats floppies.
     Non-functional requirements (NFRs) define the expected qualities of the system and are
known to drive architectural decisions [POSA1, POSA5]. They may be formulated or implied:
“our game should be fast enough and stable enough”. “A medical application should be
extremely well-tested”. “An online shop should provide an easy way to add new goods”.
     Notice all those “fast enough”, “stable enough”, “well”, and “easy” terms on the wishlist –
those are soft requirements, open to subjective interpretation and compromises. There are
also hard NFRs, either as an SLA with numbers: “your service should be available 99.999%
of the time” or as (presumably) verifiable statements: “no user should ever see the personal
data of another user”.

     Forces – the drivers of architectural decisions – include both non-functional requirements
and the business reality: it makes little sense to start a year-long development project if
competitors are expected to have their products ready in three months, and you cannot plan
for five teams if your budget is limited to two.

     Let’s take an example.
     A night vision surveillance camera may spend seconds compressing its video stream to
limit the required network bandwidth – this kind of system sacrifices low latency in favor of
low traffic. The device will need a fast CPU (probably a DSP) and lots of RAM to store
multiple frames for efficient compression.
     A night vision camera of a drone should have moderately low latency as the drone (and
likely its operator) uses the video stream for navigation. Thus it should send out every frame
immediately, except that it may still spend some time compressing the frame to JPEG to
achieve a balance between latency and bandwidth. Pushing for extremely low latency of the
camera does not help much because the whole system is limited by the delay of the radio
communication and the human operator in the loop.
    Night vision goggles or helmets are stringent on latency to the extent which no ordinary
digital system satisfies, thus expensive analog devices have to be used.
    Here we see how forces – namely, latency, bandwidth, and cost – impact all the stuff all
the way down to hardware. The same happens with multiplayer games: while a chess client
is a simple web page, a fighting tournament or a first-person shooter is very likely to need a
client-installed application that processes much of the game logic locally while relying on a
highly customized network protocol to decrease communication latency.

    Another example is the choice of programming language: you can quickly write your
system in Java or Python sacrificing its performance or you can spend much more time with
C or C++ and manual optimization to achieve top performance at the cost of development
speed. And your choice also depends on which programmers are readily available: if there
are C++ programmers waiting on the bench while those with Java skills would need to be
hired, that may well shift your decision towards writing the project in C++ because that will
give you a flying start.


   Conflicting forces
   We see that forces influence architecture. That becomes way more interesting when a
system is shaped by conflicting forces – the ones that, though opposing each other, still
need to be met by the architecture.
    Remember how old Windows used to freeze on formatting a floppy or when it
encountered one with a bad cluster? Let’s see how such things could have happened
(though the real cause was a bit different, it also came from the modules’ sharing a context).




    The system implements the function it was made for – it formats floppies. However, while
the low-level module is busy interacting with the hardware, all the modules above it have no
chance to run because they have called the driver and are waiting for it to return. The
modules are there, with the code separated into bounded contexts (the UI does not need to
care about sectors and FATs) but all of them share non-functional qualities – latency in this
case. Either the UI is responsive or the floppy driver runs a long-running action. We need the
UI and the driver to execute independently.
   Asynchronous communication
    If the components cannot communicate directly (call each other and wait for the results
returned) how should they interact? Through an intermediary where one of them leaves a
message for another. Such an intermediary may be a message queue, a pub/sub channel,
or even a data record in shared memory. The sender posts its message and continues its
routine tasks. The receiver checks for incoming messages whenever it has a free time slot.
Behold multithreading in action!




   Distribution
    Once modules run independently, we can separate them into processes and even
distribute the processes over multiple computers. That is required to address fault tolerance
and high availability and solve conflicts around scaling or locality.
   Consider a web site. Most of them follow Three-Tier Architecture:
   ●​ A frontend runs in users’ browsers.
   ●​ A backend runs on the business owner’s servers.
   ●​ A database usually runs on a single powerful server.
   This common division makes quite a lot of sense:




    Websites are accessed by many users simultaneously. Any business owner wants to pay
less for his servers, thus as much work as possible is offloaded to the users’ web browsers
which provide unlimited resources for free (from the business owner’s viewpoint). Here we
have a nearly perfect scalability – the business owner pays only for the traffic.
    Other parts of the software are business-critical and should be protected from hacking.
Such ones are kept on private servers or in a cloud. This means that the business owner
pays for the servers but still may scale their application by flooding it with money.
    The deepest layer – the database – is nontrivial to scale. Distributed databases are
expensive, consume a lot of traffic, and still scale only to a limited extent. It often makes
more sense to buy or rent top-tier hardware for a single database server than to switch over
to a distributed database.
    This is a good example of how the physical distribution of a system solves the scalability,
security, and cost conflict by choosing the best possible combination of forces for each
module. Whatever is not secure scales for free. Whatever does not scale gets assigned
expensive hardware. Whatever remains is in between.

   Another example comes from IoT – a fire alarm system. They tend to use 3 tiers as well:
   ●​ Sensors (smoke or fire detectors) and actuators (fire suppression, sirens, etc.).
   ●​ A field gateway – a kind of router the sensors and actuators are directly connected
       to.
   ●​ A control panel – some place where operators drink their coffee.
   Sensors and actuators are cheap and energy-efficient but too dumb to act on their own –
they do not react to events unless explicitly commanded to do so. The control panel is where
all the magic happens, but it may be unreachable if the network is damaged or the wireless
communication is jammed. Field gateways stand in between: they collect information from
the sensors, aggregate it to save on traffic, communicate with the control panel, and even
activate actuators if the control panel is unreachable. In this case a part of the business logic
is installed into the dedicated devices which are located within the controlled building.
     Here reliability conflicts with accuracy: a human operator makes an accurate estimate of
the threat and chooses an appropriate action, but it is not granted that we can always reach
the operator. Thus to be reliable we add an inaccurate but trustworthy fallback reaction.




   A similar pattern can be found with robotics, drones or even computer hardware (e.g. a
HDD): dedicated peripheral controllers supervise their managed devices in real time while a
more powerful but less interactive central processor drives the system as a whole.


   The goods and the price
   Let’s review what we found out.

    Modules make it easier to reason about the system, enable development by multiple
teams in parallel, and resolve some conflicts between forces. For example, development
speed against performance or release frequency against stability are solved by choosing a
programming language and release management style on a per module basis.
    The cost is the loss of some options for performance optimization between modules and
the extra cognitive load while debugging a module you are not familiar with.

   Asynchronous communication is a step forward from modules that solves more conflicts
between forces. It addresses latency and multitasking.
   We pay for that with context switches and the need to copy and serialize data transferred
in messages, making communication between participating modules slower. Debugging
asynchronous communication becomes non-trivial as one cannot single-step in the
debugger from the message sender into the message handler.

   Distribution builds upon asynchronous communication (as networks are asynchronous)
and decouples participant components in such qualities as scalability, security and locality. It
separates release cycles of the services involved and makes it possible for the system to
recover from failures of some of its components.
   The price? Even slower and more complicated communication in the now distributed
system (networks are quite laggy and unreliable) and extremely inconvenient debugging as
you need to connect to multiple components over the network.

   We see that the more isolated our components become, the more their qualities are
decoupled and the more flexible the resulting system grows. But this very same decoupling
devastates the system’s performance and makes debugging into a nightmare.

   Any moral? There is one, even a few.
   ●​ Do not overisolate. Go asynchronous or distributed only if you are forced to.
      Especially if you are actively evolving your system. Especially in an unfamiliar
      domain.
   ●​ Cohesive logic belongs together. If you split it among asynchronous or distributed
      components, it may become very hard to debug.
   ●​ Components that communicate a lot should reside together. Distributing them may
      kill performance and even break the consistency of the data.
   Four kinds of software
    Software products vary in their goals which, surprisingly, determine their structure and
operation. The main features of software make a fuzzy continuous space rather than a strict
set of well-defined classification options. Let’s examine two of its dimensions:


   Source of inputs
    Some systems receive their inputs from users via text commands or UI controls, often
mediated by a network protocol. Such inputs are highly meaningful, structured and compact
– processing a single user command often invokes a larger part of the program’s
functionality.
    Another kind of system deals with binary data or signals that come from hardware. Those
input sources have low informational payload – a digitized movie is orders of magnitude
larger than a book written in a human language and still omits many details of the original
text. Raw inputs often require context (the program’s state) to understand their meaning: the
same sequence of bits may be treated as a part of a video, audio, executable file or archive
– and the correct interpretation is known only from the command your program is running
and the name and header of the file it is processing.


   Latency constraints
    Programs that control hardware or interface with users need to respond to their inputs in
real time. Milliseconds of delay result in any kind of bad stuff that ranges from negative
reviews and lost business opportunities to lost human lives (which are the same from the
business PoV). That kind of software can never block its execution or run long calculations
and has to keep all the data involved in memory.
    Other programs are not that time-constrained – they run a single task for a long time,
accessing many files or consulting remote services in the process. They may use more
powerful decision-making algorithms and all the data in the world – but they are slower to
respond.
   Those dimensions make four corner cases that vary in architectural styles:




   Control (real-time, hardware input)




   A control application supervises several hardware or software interfaces with the goal of
keeping a certain system-wide invariant:
   ●​ A fly-by-wire program receives readings from the airplane’s sensors and adjusts its
       actuators to keep the vehicle on its course, which is the invariant.
   ●​ When a telephony gateway receives an outgoing call request from one of the devices
       that it manages, it checks the dialed number, initiates an incoming call to a matching
       interface, and connects a voice channel between the devices as soon as the
       destination accepts the call. The invariant is that calls live in pairs: if a call comes in,
       it is to be rejected or a derived call should go out of the device.
   ●​ A Container Orchestrator checks the health of the services it manages and restarts
       any one which is slow to respond to its keep-alive request, making sure that all the
       services are online.
    As a control software must react quickly, it has no time to read from storage or obtain
from other components the data it needs to make decisions. Thus it has to build and
maintain in its memory a model of the system it controls:
    ●​ An autopilot knows the last measured plane's coordinates, speed, angles and states
       of all its actuators.
    ●​ A telephony application models both the phones and accounts it supervises and the
       calls present in the system.
    ●​ A container manager remembers the state of every service it oversees, the time of
       the last health check and user request statistics (number of requests and processing
       time).

    When a program receives information from a component it controls, it updates its
in-memory model with the new data and checks if the target invariant still holds:
    ●​ A plane should remain on its course, otherwise its angles or thrust must be adjusted.
    ●​ If there is a new incoming call, a VoIP gateway must create a corresponding outgoing
        call.
    ●​ If a service is known to have not responded for a while, it must be killed and
        restarted.
    After the compensating action is initiated, the model is updated accordingly, and the
software resumes processing events. After a while it should receive events that confirm that
the invariant was restored:
    ●​ The new sensor readings will show that the plane is back on its course.
    ●​ The outgoing call will have been accepted and the gateway will connect the voice
        path between the call parties.
    ●​ The container will have been restarted successfully and will be serving user requests.

    The flow of changes through the system is M-shaped: it starts as a low-level event, gets
interpreted by a hardware driver or protocol stack, and goes up to an Orchestrator, which
updates its model and decides if there should be any reaction, which would then go all the
way down to the same or another low-level interface.


   Variants
   At the architectural level, control systems are event-driven – their components
communicate by messages. There are several architectures I am aware of:
   ●​ Monolith is the simplest and fastest implementation, usually tiny enough to run
      everything in a single super loop.
   ●​ Plain (choreographed) Actors fit systems of trivial logic but massive scale, like
      messenger backends. Each actor models the component (remote device or user) it
      interacts with, and there is no global model except for a registry of actors.
   ●​ Pedestal is a better solution for complicated (cohesive) systems that need centralized
      management. In it, the Orchestrator (called Control or Mediator [GoF]) contains the
      whole system’s model and integration logic. Each hardware component is
      encapsulated with a driver which hides its specifics from the business logic that
      resides in the hardware-agnostic, thus reusable and portable, Orchestrator.
   ●​ A Hierarchical Orchestrator can manage even more complex systems. The
      Orchestrator may run synchronously with polymorphic specialized components or
      asynchronously. In the last case each sub-orchestrator reacts independently based
   on its own model but also sends a notification to the high-level component which
   builds a global strategy and configures the smaller models of sub-orchestrators.




Patterns
The following patterns are prominent in control software:
●​ Actors – partitioning the domain into self-consistent asynchronous entities allows fine
   control over the order of execution of system activities, provided that we run a
   preemptive scheduler (from POSIX real-time threads or RTOS) – we can assign top
   priority to reading data from communication interfaces (which would quickly overflow
   if the data is not retrieved), make reacting to events a bit less urgent, and still have
   leftovers of our CPU time for such long-running tasks as file access or strategic
   planning.
●​ Proactor – almost every component is single-threaded, reactive, and non-blocking,
   which makes the system very responsive. The downside is being unable to represent
   a multi-step scenario as a single function, which is usually unimportant as no
   predefined scenario ever survives event-driven reality unshattered. Following a
   planned path leads directly to your grave. Proceed stepwise, checking for dangers
   every millisecond, being ready to jump away from any approaching trouble.
●​ Mediator [GoF] (a kind of Orchestrator) – when you rely on information from and
   manage several devices or interfaces, you need a single entity that knows what is
   going on, makes informed decisions and dispatches commands to be executed. It
   integrates all the lower-level components into a coherent system. It is a Mediator.
●​ Pedestal (a kind of Hexagonal Architecture) – hardware components quickly become
   obsolete, and if you want your software to survive for a decade, you must be able to
   change them at will. And if you want to run, test, and debug your code on your
   desktop, you often need to stub or mock the hardware. Therefore wrap each
   hardware component with a dedicated driver that provides a generic interface to the
   upper layers of the system. This way you will be able to emulate or replace the
   hardware together with its driver because a driver conceals peculiarities and even the
   existence of the hardware it adapts.
    ●​ Hierarchy – if you manage a variety of interfaces that have the same role (telephony
       protocols, account providers, or payment systems) you want to make them
       polymorphic towards your main application logic, which is simpler if it does not need
       to address tens or hundreds of special cases. In other domains, like IIoT, you may
       need to start reacting immediately with little precision and correct your actions after
       you have spent more time on better planning, which is achieved through a hierarchy
       of feedback loops.

Very complex hardware with tens or hundreds of components is usually managed by an Operating System (a kind
of Microkernel architecture) with multiple control applications that have specific roles and govern distinct
subsystems. An extensively documented real-world example is AUTOSAR which is too vast a topic to discuss here.

    Implementation
    Even though we may (or may not) see State [GoF] (aka Objects for States [POSA4])
close to hardware or protocol interfaces, the higher-level logic tends to be coded as a
decision tree (with explicit conditions or polymorphic Strategies [GoF]) because it depends
on multiple parameters which would make too many combinations to write down as state
classes.
    System components (actors) have private in-memory data and communicate only by
messages. They are usually single-threaded and non-blocking (Proactor) – this way, the only
locks in the system are those protecting the actors’ message queues and the global memory
manager, which don’t contain anything complicated to block on for a noticeable time. And as
nothing ever blocks, the whole system is extremely responsive.
    Messages may be dispatched through multilevel index arrays or Visitors [GoF]. Message
queues may be shared (a queue per thread priority) or private (a queue per component).
With shared queues the destination of a message must either be resolvable from its type
(when there is a single instance of every kind of system component) or stored in the
message’s header.


    Interactive (soft real-time, user input)




    An interactive software deals with users who expect it to provide immediate feedback to
their actions. Examples include:
    ●​ Desktop and mobile applications, from text editors to browsers.
    ●​ Simple games, like chess or tetris.
   ●​ UI of embedded devices, such as clocks or air conditioning systems.

    The user interface layer (Separated Presentation) receives input (mouse, keyboard /
keypad, or touchscreen events), interprets it as a user action based on the current
application’s state (pressing enter in a text editor may break a line of text in two, begin a new
line, or even activate a menu item), forwards the action to the lower levels of the software
and displays any feedback received, producing a U-shaped flow.


   Variants
   Interactive systems vary in a couple of ways:
   ●​ The presentation layer may wait for the business logic to execute the user’s action,
       blocking further user input and screen updates (air conditioner controller), or it may
       asynchronously pass the command to the lower layer and continue processing new
       user input and showing progress of the already running tasks (many games) while
       the main program is busy with the command.




   ●​ There may be dedicated modules for processing user input and output (MVC family
      of patterns) or both may pass through the same stack of components (MVP family).
      The asymmetric approach deals with raw controller input, which is what most games
      need, while the bidirectional flow operates UI widgets provided by the host OS or GUI
      framework.




   Patterns
   You will likely encounter:
   ●​ Separated Presentation – the business logic is unaware of the implementation of the
      UI layer, though this may not be the case with some games that rely on game
      development frameworks. This pattern is usually implemented by:
      ○​ Model-View-Presenter (MVP) – two input layers, namely: a view which receives
          input and shows output and a presenter which translates between the business
          logic, called model, and the view.
      ○​ Model-View-ViewModel (MVVM) also has two layers, but the intermediate
          ViewModel binds to the view and bears its state.
      ○​ Model-View-Controller (MVC) separates the input (controller) from the output
          (view).
   ●​ State [GoF], subclassed by [POSA4] into Objects for States, Methods for States, and
      Collections for States, is prominent in games, though it may not always be
      implemented explicitly.
   ●​ Flyweight, Command, Observer and many other [GoF] patterns originated with
      desktop software and may often appear in games.


   Implementation
   The presentation layer may be called into by the desktop environment or it may run in a
dedicated thread, for example, to play animations.
   The business logic is likely to rely on its own threads, at least for long-running actions.
   The presentation would usually receive (subscribe to) updates from the business logic.


   Streaming (continuous, raw data input)




   A streaming system processes a long sequence of similar events or data packets,
usually by transforming individual items in a predetermined way:
   ●​ Each party in an audio call or video conference deals with incoming and outgoing
        media streams. For example, incoming audio stream processing involves: saving
        audio packets to a jitter buffer to restore their order, compensation for lost packets,
        decoding, equalization, and playback. Outgoing audio passes through the following
        steps: echo suppression or cancelation, noise reduction, equalization, encoding,
        adding network headers, and sending packets to the network.
   ●​ An image recognition system applies a long sequence of transformations to every
        input image.
   ●​ Hardware often works with streams. For example, a CPU instruction pipeline
        comprises at least: instruction fetching, instruction decoding and register fetching,
        execution, memory access, and register writeback. High-end processors may involve
        up to 20 stages.
   ●​ Many UNIX command-line tools process streams of lines of text, allowing for complex
        text processing to be done by chaining pre-existing utilities [DDIA].
    Streaming usually passes data through a chain of transformations (pipeline) which differ
in functionality but stay at about the same level of abstractness – there are no managers or
hierarchy. Such a –-shaped structure allows for each specialized component to process its
own chunk of the stream in parallel to the other system components, which increases the
system’s throughput but suffers from moderate to high latency.


   Variants
   As Pipelines can exploit multiple CPU cores and specialized hardware, they are found
everywhere from lowest-level firmware to large-scale distributed systems. [DDIA] classifies
them into:
   ●​ Stream processing, where the pipeline is always alive waiting for more input to come.
   ●​ Batch processing, where the pipeline runs till it finishes processing an input file.


   Patterns
   ●​ Pipes and Filters is the stream processing pattern that describes pipelines: the
       system is built of filters (individual data processing steps) connected through pipes
       (data channels).
   ●​ Choreographed Event-Driven Architecture (EDA) and Data Mesh are tree-like
       pipelines that process streams of domain events or data, respectively.
   [EIP] is full of patterns for the distributed processing of event streams.


   Implementation
    Every component is likely to run in its own thread or process and be unaware of other
components – it only knows where to pull its input from and push its output into. One
common challenge is to slow down a too fast data producer or scale data consumers when
too much intermediate data accumulates in the channel between them.


   Computational (single run, user input)




   Finally, there is a large group of applications created to process long-running commands:
   ●​ A scientific calculation runs for days or weeks to provide insight into the physical
      reality or validate a new theory.
   ●​ A compiler creates a platform-specific binary by processing text files with the
      program’s code.
   ●​ An interpreter runs scripted actions on its user’s behalf.
    In each case the application starts with parsing (interpreting) its input, proceeds to
execute it in a stepwise (and likely looped) manner, and finishes by outputting results of the
run, making a W-shaped flow.


   Variants
    Some computational systems are single-use with a hard-coded task (calculation of Pi)
while others can execute a variety of user scenarios (script interpreters).


   Patterns
    Long-running programs with user input are probably the most common, ancient, and
well-studied kind of software, which also inspired many design patterns. Those of special
significance are:
    ●​ Interpreter that supports very complex user commands.
    ●​ Facade [GoF] or Process Manager (kinds of Orchestrator) that executes a user
        command as a sequence of calls to lower-level components.


   Implementation
    There can be some kind of parser (complex for SQL or very simple for command-line
parameters) that transforms user input into a syntax tree or a set of flags, respectively. Then
there is a kind of main loop which iteratively executes actions, pre-defined or encoded in the
parsed tree, until an exit condition is met or the entire input has been processed.
    Any calls to external components (OS or libraries) are likely to be blocking as the
computation does not need to react quickly to any additional input – actually, it does not read
any input or change its behavior for the entire duration of its run.
    Parts of computations may be offloaded to SIMD or GPU / TPU because that greatly
speeds up number crunching which is often characteristic of long-running calculations.


   Mixed cases
    Most real-life software is too complex to fit the classification outlined above. It tends to
merge the paradigms either by mixing them to find a middle ground or by implementing two
or three of them at once. Let’s inspect a few random examples to see how that works:
   Camera




   A digital camera incorporates subsystems of different kinds:
   ●​ There is an interactive user interface that receives commands for other components
       and displays either the video stream from the matrix or the camera’s settings menu.
   ●​ A control layer provides feedback loops to keep the camera focused on a selected
       object and preserve the overall brightness level and color balance when shooting in
       automatic mode.
   ●​ An image processing pipeline applies noise reduction, rescaling, and color correction,
       then either passes the resulting frames to the UI to show them on the screen or
       proceeds with compressing the frame and storing it as a file.


   3D action game




   Games with 3D graphics often bypass the host OS’ desktop environment and access the
underlying hardware drivers to achieve fine control and improved performance. Such
applications, though pretending to be interactive software driven by user input, strongly
resemble control systems by polling hardware with fixed frequency (the game’s frame rate).
SQL database




SQL databases support several kinds of user commands:
●​ Data definition and data control languages (DDL / DCL) manage the database’s
   metadata: table definitions and user permissions, respectively.
●​ Data manipulation and data query languages (DML / DQL) write to and read from the
   tables.
●​ Procedural language (PL) programs user-defined functions (stored procedures).

Each kind of command is processed in a unique way:
●​ When the parser recognizes a DDL or DCL request, it calls a corresponding method
   that reads or modifies the metadata. If a table is to be altered, the action will either
   lock the table for the duration of operation or require a complicated workaround to
   allow other sessions to access the table while it is being restructured.
●​ DML or DQL input is compiled into a tree of elementary operations (reads,
   conditions, joins, etc.) which is then passed to the query optimizer to be rearranged
   into a linear sequence of operations that accounts for table sizes and index types.
   The execution of the resulting pipeline depends on its type:
   ○​ As a query (DQL) does not change anything, it merely reserves a virtual snapshot
       of the current state of the tables, runs the compiled pipeline on the snapshot
       (probably taking quite a while), streams the output to the client and, finally,
       releases the snapshot.
   ○​ Commands (DML) modify data, thus they involve a few extra steps. A snapshot is
       allocated as well, however, now it is writable, storing all the changes to the
       database the command’s pipeline makes. Every change is also written to a
       Write-Ahead Log (WAL) buffer. When the pipeline or a wrapping transaction
       completes, the database engine ensures that the data changed in the snapshot is
       still unchanged in the main database. In case of a conflict the snapshot and WAL
          buffer are dropped, a new snapshot is allocated on top of the conflicting changes
          in the main storage, and the command is re-applied. As soon as there are no
          conflicts, the WAL buffer is flushed to the WAL file, which is the single source of
          truth for the database’s crash recovery. After that the changes from the snapshot
          are integrated into the main data storage, marking any updated data structures as
          dirty. The snapshot and WAL buffer are released, the command returns the
          number of rows it changed to the user, and another background thread lazily
          flushes the dirty data to the file system or network storage.
      Snapshotting (MVCC) allows long-running queries (OLAP) to return consistent data
      (without reporting any concurrent changes from commands) and commands (OLTP)
      to commit with no need to lock database records.
   ●​ PL requests are identified by keywords and forwarded to a PL-dedicated parser
      which checks their syntax, compiles the user-defined functions into some kind of
      pseudocode and stores them for further use by queries or commands.

   Here we have:
   ●​ Dynamically created streaming pipelines that represent DQL and DML requests.
   ●​ Heavy reliance on parsers and compilers, like in computational software.
   ●​ A long-running main application that deals with multiple user requests that often need
      to be executed quickly, like in interactive applications.
   [DDIA] is dedicated to the implementation of databases, which are indeed way more
complex and varied than what I outlined above.


   Summary
   We can discern four kinds of systems that differ in their goals, architecture, and code:
   ●​ Control – supervises hardware and must react with extremely low latency. It never
      blocks and relies on an in-memory model of the system it manages.
   ●​ Interactive – deals with users and should handle their actions while providing
      feedback in near real time. Its user-facing layer tends to be separated from the main
      logic.
   ●​ Streaming – processes boring sequences of blocks of data. Such systems are
      usually assembled from single-purpose components.
   ●​ Computational – performs a long-running calculation. It parses user input to prepare
      its task, then goes deep into the engine for its execution and, finally, pops up the
      result.

   Complex real-world software usually involves two or three of these approaches.
   Arranging communication
   As a project grows, it tends to become subdivided into services, modules, or whatever
you call the components that match its subdomains (or bounded contexts, if you prefer the
[DDD] convention). Still, there remain system-wide use cases that require collaboration from
many or all of the system’s parts – otherwise the components don’t even form a single
system. Let’s see how they can be integrated.




   As integration is not unique to distributed systems – it is present even in smaller
programs that need to make data, functions, and classes work together – we’ll take a look at
programming and architectural paradigms next.


   Programming and architectural paradigms
    Sharing a database is the greatest sin when you architect Microservices yet
Space-Based Architecture is built around shared data. How do these approaches coexist?
Does Microservice Architecture make any sense if blatantly violating its principles still results
in successful projects?
    Another programming paradox holds a clue. There was C. Then there came C++ to kill
C. Then we’ve got Rust to kill C++. Now we have C, C++, and Rust, all of them alive and
kickin’.


   Technologies are specialized
     When a new technology emerges, it must show its superiority over existing mature
methods. In most cases that is achieved by specialization. Is a car superior to a donkey? It
depends. Probably yes, when there are good roads, plenty of gas, and spare parts. A car is
narrowly specialized, thus some areas have successfully adopted cars, while others still rely
on donkeys.
     The same holds true for programming languages and architectures. C is good when you
work close to hardware and need complete control over whatever happens in the system.
C++ is great at partitioning business logic, but it lost the simplicity of its predecessor. Rust
will likely shine in communication libraries, which are often targeted by hackers, though we
have yet to see its wide adoption. Hence the usefulness (and choice) of a tool or
programming language depends on the circumstances.

   Let’s turn our attention to your average code. It often mixes together:
   ●​ Object-oriented programming that divides the application into a tree of loosely
       interacting pieces.
   ●​ Functional programming, with the output of one function becoming the input to
      another, method chaining included.
   ●​ Procedural programming, where multiple functions access the same set of data,
      which also happens inside classes whose many methods operate their private data
      members.
   Each programming paradigm fits its own kind of tasks. Moreover, the same three
approaches reemerge at the system level:


   Object-oriented (centralized, shared nothing) paradigm –
orchestration
     Almost every software project is too complex for a programmer to keep all the details of
its requirements and implementation in their mind. Notwithstanding, those details must be
written down and run as code.
     The good old way out of the trouble is called divide and conquer. The global task is
divided into several subtasks, and each subtask is subdivided again and again – till the
resulting pieces are either simple enough to solve directly or too messy to allow for further
subdivision. Essentially, we need to split our domain’s control, logic, and data into a single
hierarchy of moderately sized components.
     We have heard a lot about keeping logic and data together: an object (or actor, or
module, or service – no matter what you call it) must own its data to assure its consistency
and hide the complexity of the component’s internals from its users. If the encapsulation of
an object's data is violated, the object’s code can neither trust nor ever restructure it. On the
other hand, if the data is bound to the logic that deals with it, the entire thing becomes a
useful black box which one does not need to look into to operate.
     Adding control to the blend is more subtle, but no less crucial than the encapsulation
discussed above. If an object commands another thing to do something, it must receive the
result of the delegated action to know how to proceed with its own task. Returning control
after the action is conducted enables separation of high-level supervising (orchestration,
integration) logic from low-level algorithms which it drives, adding depth to the structure.




  The ability to address complex domains by reducing the whole to self-contained pieces
makes object-oriented design ubiquitous. This paradigm, when applied to distributed
systems, gives birth to Microservices, Orchestrated Services, and Service-Oriented
Architecture.




   Functional (decentralized, streaming) paradigm – choreography
    Sometimes you don’t need that level of fine-tuning for the behavior of the system you
build – it operates as an assembly line with high throughput and little variance: its logic is
made of steps that resemble work stations along a conveyor belt through which identically
structured pieces of data flow. In that case there is very little to control: if an item is good, it
goes further, otherwise it just falls off the line. Here the control resides in the graph of
connections, the domain logic is subdivided, while the data is copied (or, more rarely,
moved) between the components.




   Functional or pipelined design is famous for its simplicity and high performance as the
majority of processing steps can be scaled. However, its straightforward application lacks the
depth needed for handling complex processes, which would translate into webs of relations
between hundreds of functions present at the same level of design. It is also inefficient for
choose-your-own-adventure-style (control) systems where too many too short conveyor belts
would be required, negating the paradigm’s benefits. And it may not be the right tool for
making small changes in large sets of data as you’ll likely need to copy the whole dataset
between the constituent functions.
   In distributed systems the functional paradigm is disguised as Choreographed
Event-Driven Architecture, Data Mesh, and various batch or stream processing [DDIA]
Pipelines.




   Procedural (data-centric) paradigm – shared data
     The final approach is integration through data. There are cases where the domain data
and business logic differ in structure – you cannot divide your project into objects because
each of the many pieces of its logic needs to access several (seemingly unrelated) parts of
its data.




    In the data-centric paradigm logic and data are orthogonal. There are two ways to deal
with the control:
    ●​ In procedural programming, like in object-oriented paradigm, control is implemented
        inside the logic, making the logic layer hierarchical (orchestrated), as on the diagram
        above.
   ●​ Another, much less common, option relies on Observer [GoF] to provide data change
      notifications, resulting in decentralized (choreographed) application logic, as shown
      below.




   The data-centric approach works well for moderately-sized projects with a stable data
model (like reservation of seats in trains or the game of chess). The best-known distributed
data-centric architectures include Services with a Shared Database and Space-Based
Architecture.




   Composite cases
   The three programming paradigms tend to collaborate:
   ●​ An ordinary class is object-oriented on the outside but procedural inside: each of its
      methods can access any of its private data members. Moreover, a class method
      may chain function calls, applying the functional paradigm to two or three lines of its
      code.
   ●​ Cell-Based Architecture tends to use choreography (pub/sub) between Cells and
      orchestration or communication via a shared database inside them [DEDS].
   ●​ A system of Services (or Space-Based Architecture) may be integrated through both
      Orchestrator and Shared Database (or processing grid and data grid, respectively),
      see Sandwich.


   Reality is more complex
    We have reviewed a few cases directly supported by common programming languages.
However, there is a wide variety of possible combinations of (at least) the following
dimensions, each making a unique programming paradigm:
    ●​ Synchronous (method calls) vs asynchronous (messaging), with closely related:
        ○​ Imperative vs reactive.
        ○​ Blocking vs non-blocking.
    ●​ Centralized (orchestrated) vs decentralized (choreographed) flow.
    ●​ Shared data (tuple space) vs shared nothing (messaging).
    ●​ Commands (actors) vs notifications (agents).
    ●​ One-to-one (channels) vs many-to-one (mailboxes) vs one-to-many (multicast) vs
        many-to-many (gossip) communication.
    Some of the combinations look impossible or impractical, others are narrowly specialized
thus uncommon, while many more are commonplace. Discussing all of them would require
insights from people who have used them in practice and would likely take a dedicated book.


   Summary
    We have deconstructed the most common programming paradigms into their driving
forces and shown how those forces shape distributed architectures:
    ●​ An object-oriented system relies on hierarchical decomposition of a complex domain,
       just like SOA and Orchestrated (Micro-)Services do.
    ●​ Functional programming streams data through a sequence of transformations, which
       is the idea behind Choreographed Event-Driven Architecture and Data Mesh.
    ●​ Procedural style lets any piece of logic access the entire project’s data, resembling
       Space-Based Architecture and Services with a Shared Database.

   Now let’s examine each of these approaches in depth:


   Orchestration
   The most straightforward way to integrate services is to add a coordinating layer, called
Orchestrator after the person that assigns parts in an orchestra, on top of them:
    The good thing is that your Orchestrator has explicit code for every use case it covers
and every running scenario gets an associated thread, coroutine, or object so that you are
able to attach to the Orchestrator and debug any use case step by step. Nor do you have to
worry about keeping the state of the services consistent as they are passive with all the
changes in the system being driven by the Orchestrator.
    Orchestration is the default approach for single-process (desktop) applications where it is
faster to call into an orchestrated module and return than to send it a message. However, in
distributed systems orchestration doubles the communication overhead (when compared to
choreography or shared data) as every method call into an orchestrated service uses two
messages: request and confirmation.


   Roles
   In a backend which serves client requests an Orchestrator takes the role of Facade
[GoF] – a module that provides and implements a high-level interface for a multicomponent
system. It sends requests to the underlying services and waits for their confirmations – the
mode of action that can be wrapped in an RPC (remote procedure call). The state of each
scenario that the facade runs resides in the associated thread’s or coroutine’s call stack (for
Reactor or Half-Sync/Half-Async implementations, respectively) or in a dedicated object (for
Proactor).




    A Facade also supports querying the services in parallel and collecting the data returned
into a single message through the Splitter and Aggregator patterns of [EIP]. That reduces
latency (and resource consumption as the whole task is completed faster) for scatter-gather
requests when compared to sequential execution.




   Embedded and systems programming – the areas that deal with automating control of
hardware or distributed software – employ Orchestrators as Mediators [GoF] – components
that keep the state of the whole system (and, by implication, any hardware it may manage)
consistent by enacting a system-wide reaction to any observable change in any of the
system’s constituents. A mediator operates in non-blocking, fire-and-forget mode which is
more characteristic of choreography, to be discussed below. This also means that you will
not be able to debug a use case as a thread – because there are no predefined scenarios in
control software!




   Such a difference may be rooted in the direction of the control and information flow: in a
backend it comes as a complex, high-level request while a control system reacts to a flood of
low-level events.


   Dependencies
    By default an Orchestrator depends on each service which it manages – that means that
a change in a service’s interface or contract – caused by fixing a bug, adding a feature, or
optimizing performance – requires corresponding changes in the Orchestrator. That is
acceptable as the Orchestrator’s client-facing, high-level logic tends to evolve much faster
than the business rules of the lower layer of services, therefore the team behind the
Orchestrator, unrestricted by other components depending on it, will likely release way more
often than any other team. However, as the number of the managed services and the
lengths of their APIs increase, so does the amount of information that the Orchestrator’s
team must remember and the influx of changes which they must integrate in their code. For
a large project the workload of supporting the orchestration layer may paralyze its
development – that was a major reason behind the decline of Enterprise SOA where ESB
used to orchestrate all the interactions in the system, including those between domain-level
services and components of the utility layer.




    Another option, which appears in Plugins and develops in Microkernel and Hexagonal
Architecture, stems from dependency inversion: the Orchestrator defines an SPI (service
provider interface) for every service. That makes each service depend on the Orchestrator
so that a single Orchestrator’s team does not need to follow updates of the multiple services’
APIs – instead it initiates the changes at its own pace. However, with that approach the
design of an SPI requires coordination from the teams on both sides of it and the once
settled interface becomes hard to change. The most famous example of modules that
implement SPIs are OS drivers.




    Furthermore, some domains develop that idea into a Hierarchy: when services
implement related concepts, they may match a single SPI, making the Orchestrator simpler
(as there is no further need for its developers to remember multiple interfaces). That is the
case with telecom or payment gateways and it may also be found with trees of product
categories in online marketplaces.




    All kinds of orchestration allow for an easy addition of new use cases which may even
involve new services as that changes nothing in the existing code. However, removing or
restructuring (splitting or merging) previously integrated services requires much work within
the orchestrator, except for in a Hierarchy where all the services implement the same
interface which means that the code in the Orchestrator does not depend (much) on any
specific child.
   Mutual orchestration
    In some systems there are several services that have their own kinds of clients (for
example, employees of different departments). Each of the services tries hard to process its
clients’ requests on its own but occasionally still needs help from other parts of the system.
This creates a paradoxical case where several services orchestrate each other:




    As each of the services depends on the APIs of the others, any change to any interface
or composition of such a system requires consent and collaboration from every team as it
impacts the code of all the services.
   In real life services are likely to be layered, with their upper layers acting as both internal
and external Orchestrators. Layering isolates interdependencies to the relatively small
application-level components and resolves, to an extent, the seemingly counterintuitive case
of mutual orchestration as now there is an explicit, though fragmented, system-wide
orchestration layer.




   Summary
   Orchestration represents use cases as a code, allowing for an orchestrated system to
support many complex scenarios. Dealing with errors is as trivial as properly handling
exceptions. This approach trades performance for clarity.


   Choreography
    Another integration option, named choreography after seemingly spontaneous
interactions between dancers, is to build a Pipeline to pass every client’s request through a
chain of components:




    In that case there is no owner for workflows – each request is just a data packet which is
transformed multiple times as it passes through the Pipeline. Debugging is mostly limited to
reading logs as there is no dedicated component to connect a debugger to for single-step
execution of a use case. Nor is there a single piece of code to define each of the
system-wide scenarios – their logic emerges from the graph of event channels between
services and from message types that each involved event handler sends. Maintaining the
consistency of the services’ states is the responsibility of the services themselves as there is
none to supervise them.
    On the bright side, there is no communication overhead caused by response messages
as there are no responses – the processing cost is one message per service, half of the cost
for an orchestrated architecture. Still, messages in choreographed systems tend to be longer
than those used with orchestration as each message needs to carry the entire request’s
state – there is no Orchestrator to own the state and distribute parts of the request’s payload
among involved services.




    Latency may also be suboptimal as parallelizing execution of a request is easier said
than done because in a purely choreographed system there is no place (called Aggregator
[EIP]) to collect multiple related messages, which also means that there is no associated
cost in resources (RAM and CPU time) for storing their payloads. Please note that an
Aggregator, when added, starts orchestrating the system – it stands between the client and
services and meddles with the traffic and logic. It spends resources to store the received
messages for aggregation, and the messages start forming request/confirm pairs – which
are characteristic of orchestration.




    Still another trouble with choreography comes from its weakness in error processing.
When a service in the middle of a request processing pipeline encounters an error, it cannot
generate the normal output which would have been sent further downstream. One option is
to fill in a null (or error) value but in that case each receiver of the message should
remember to check for null and know how to deal with the error. Another way is adding a
dedicated error channel for each service to push failed requests into, but that complicates
the high-level system’s architecture. Moreover, a failure in the middle of processing a
request may cause the services to end up with inconsistent data if no special attention (i.e. a
new kind of request to compensate the original one) is paid to roll back the partial change.
    Please note that all of the above is comfortably handled by an Orchestrator. Essentially,
the exception handling, which an Orchestrator covers within its code, in a choreographed
system escalates to the system’s architecture level.




   Early response
     The ordinary mode of action for a pipeline – sending the final results of processing to the
client – requires either for the tail of the pipeline to send data to its head or for existence of a
stateful intermediate component – Gateway – to receive the client’s request, forward it to the
head of the pipeline, wait on the pipeline’s tail for the result of processing, and return it to the
client. That is necessary because a client would usually open a single connection which is
impossible to share between multiple services, namely the (receiving) head and (sending)
tail of the pipeline.




     The gateway, if used, may parallelize processing of scatter-gather requests by turning
into an API Gateway which is a kind of Orchestrator. Which means that the system changes
its paradigm from choreography to orchestration.




   It is possible to avoid both adding a Gateway and having the cyclic dependency if clients
don’t immediately need the final results of processing their requests. In such a case the
service which receives the original request does its (first) step of processing, sends the
response to the client, and then notifies services down the pipeline. Though such a use case
seems to be unlikely, it happens in real life, for example, with pizza delivery. As soon as a
buyer fills in their contact details and pays for the food, the order can be confirmed and
forwarded to the kitchen. When it is ready it’s forwarded to the delivery, and finally the
physical goods appear at the buyer’s door.




    Early response allows for choreography to shine in its purest form: with extensibility, high
performance, but also high latency. A similar approach may be used in Service-Based
Architecture (aka Macroservices) for communication between the services (bounded
contexts [DDD]) if they only need to notify each other of events without waiting for
responses.


   Dependencies
   A pipeline may be built with downstream or upstream dependencies or with a shared
schema.
   If services communicate through commands, each service depends on all the direct
destinations of its commands as it must know each of the APIs which it uses. This mode of
communication is mostly used with Actors that power embedded, telecom, messengers, and
some banking systems. Downstream dependencies make it easy to add input chains
(upstream services that deal with new hardware or external clients) although changing
anything at the output end of the pipeline is going to break the input parts that send
messages to the component changed.
    Upstream dependencies come from the publish/subscribe model (Event Collaboration)
where each service broadcasts notifications to any interested subscriber about what it has
done. This way of building systems engines Event-Driven Architecture which is used in
high-load backends. Extending or truncating an already implemented request processing
tree is as easy as adding or removing subscribers to existing events but the creation of a
new event source will require changes in the downstream components. The easy addition of
downstream branches supports new customer experiences and analytical features which
businesses are hungry for.
    The final option is for the entire pipeline to use a uniform message format (Stamp
Coupling) which often contains one dedicated field per service involved. This way a service
depends only on the message header (with the list of the fields and a record id) and the
format of the single field it reads (stores data) or writes (retrieves data as a Content Enricher
[EIP]). That works well with system-wide queries but binds all the services to the schema of
the message in a way similar to accessing a shared database (to be discussed below). Such
an architecture decouples the services to the extent that any of them can be freely added or
removed, together with the message field(s) it fills or reads.




    A peculiar feature of choreography is the ability to cut and cross-link pipelines with
compatible interfaces by changing a single service (or even system configuration if you build
it with communication channels). That gives it a lot of flexibility – as long as you can
comprehend all the dependencies (and channels) in the system, which becomes non-trivial
as it grows.
   Multi-choreography
    It is very common for a service to participate in multiple pipelines, especially if it owns a
database – as there should be a use case which fills in the data and at least one other
scenario which reads from that database. Each pipeline makes the service depend on one or
more of the interfaces it communicates with, which often belong to multiple services, thus
increasing the coupling between system components and impairing future structural
changes.




   Summary
   Overall, choreography seems to be a lightweight approach that prioritizes throughput
over latency and is suitable for highly-loaded scenarios of limited complexity. However, a
choreographed system will likely become unintelligible if it is made to support more than a
few use cases.
   There is a decent overview from Microsoft.


   Shared data
   The final approach is integration through shared data (Shared Repository):




    The shared data is a “blackboard” available for each service to read from and write to. It
is passive (as controlled by the services) and does not contain any logic except for the data
schema, which represents a part of the domain knowledge. That makes communication
through shared data the antipode of orchestration, which also features a shared component,
namely an Orchestrator, which is, however, active (controls services) and contains business
logic, not data.
    Shared data can be used for storage, messaging, or both:
   Storage
     The most common case of shared data is persistent storage (usually a database,
sometimes a file system) for a (sub)domain that comprises functionally independent services
which operate on a common dataset. For example, a ticket purchase service and a ticket
refund service share a database of ticket details. The ticket purchase service reads in the
available seats and fills in ticket data for purchases. The ticket refund service should be able
to find all tickets bought by a user and delete the user data from seats refunded. The only
communication between the purchase and refund services is the shared database of tickets
or seats, so that one of them sees the changes made by the other the next time it reads the
data.




   With this model the services don’t depend on each other – instead, they depend on the
shared (domain) data format and the database technology. Thus, it is easy to add, modify, or
remove services but hard to change the shared data structure or the database vendor.




     Services usually need to coordinate their actions. Commonly, services with a shared
database rely on a messaging Middleware for communication. Users of our ticketing system
will want to be notified (through email, SMS or an instant message) when a free seat that
they are interested in appears. We’re not going to complicate either of the existing services
by integration with instant messengers, so we will create a new notification service, which
must track each returned ticket to see if any user wants to buy it. This is easily implemented
by the refund service publishing and the notification service subscribing to a ticket refund
event, mixing in a bit of choreography into our data-centric backend.




    Another case is found with data processing pipelines where an element may periodically
read new files from a folder or new records from a database table to avoid implementing
notifications. This increases latency and may cause a little CPU load when the system is
idle, but is perfectly ok for long-running calculations.
    Finally, there is the rarely used option of an external Scheduler which selects the
services which should run based on the data available. This is known as Blackboard
System, and something similar happens in 3D game engines. The Scheduler (which in this
case serves as an Orchestrator) is needed when CPU (or GPU or RAM) resources are much
lower than what the services would consume if all of them ran in parallel, thus they must be
given priorities, and the priorities change based on the context which is regularly estimated
from the latest data.




There is no clear distinction between Proxy and Orchestrator, and between Middleware and Shared Repository.
Their topologies are identical, and functionality is often intermixed. Indeed, a database can be used for
messaging, as we see below, and many communication frameworks store the history of messages; while the
managing layer can both provide protocol support and implement use cases, as seen with API Gateways.
Scheduler, which is normally a Proxy with a simple round-robin or preemption algorithm, in Blackboard is
delegated complex strategic planning, which turns it into an Orchestrator.
   Messaging
    The other, not as obvious, use case for shared data is messaging, which is implemented
by the sender writing to a (shared) queue (or log) while the recipient is waiting to read from
it. Queues can be used for any kind of messages: request/confirm pairs, commands, or
notifications. Each service may have a dedicated queue (either input for commands mode or
output for notifications), a pair of queues (messages from the service’s output are duplicated
by an underlying distributed Middleware to input queues of their destinations), or there may
be a queue per communication channel, or a single queue for the entire system (or one
global-level queue per message priority) with each message carrying destination id (for
commands) or topic (for notifications).




     The use of shared data for messaging turns our data store into a Middleware. The
dependencies are identical to those in choreography – each service depends on the APIs of
its destinations for commands or its sources for notifications.
     There should be a means for the recipient of a message to know about its arrival so that
it starts processing the input. Usually a messaging Middleware implements a receive()
method for the service to block on. However, very low latency applications, like HFT, may
busy-wait by repeatedly re-reading the shared memory so that the service starts processing
the incoming data immediately on its arrival, bypassing the OS scheduler. This is the fastest
means of communication available in software.


   Full-featured
    Finally, some (usually distributed) data stores implement data change notifications. That
allows for the services to communicate through the data store in near real-time, removing
both the need for an additional Middleware and interdependencies for the services. Such a
system follows the Shared Repository pattern of [POSA4] which was rectified as
Space-Based Architecture. In our example, the available seats notification service
subscribes to changes in the seats data in the database – this way it does not need to be
aware of the existence of other services at all. We can also move the email notifications logic
of the ticket purchase service into a separate component which would track purchases in the
database and send a printable version of each newly acquired ticket to the buyer’s email
address which can be found in the ticket details in the database.




   Summary
     Communication through shared data is best suited for data-centric domains (for example,
ticket purchase). It allows for the services to be unaware of each other’s existence, just as
they are with orchestration, but the structure of the domain data becomes hard to change as
it is referenced all over the code. Shared data may also be used to implement messaging.


   Comparison of communication styles
   We have briefly discussed three approaches to communication: orchestration,
choreography, and shared data. Let’s recall when it makes the most sense to use each of
them.
   ●​ Orchestration is built around use cases. They are easy to program and add, no
      matter how complex they become. Thus, if your (sub)domain is coupled, or your
      understanding of it is still evolving, this is the way to go, as you will be able to change
      the high-level logic in any imaginable way because you express it as convenient
      imperative code.
   ●​ Shared data is all about… er… domain data. If you really (believe that you) know
      your domain, and it deals with coupled data – this is your chance. You may even add
      in an Orchestrator if there are use cases that involve multiple subdomains. The
      business logic is going to be easy to extend while changes to the data schema are
      sure to cause havoc.
   ●​ Choreography pays off for weakly coupled domains with a few simple use cases. It
      has good performance and flexibility, but lacks the expressive power of orchestration
      and becomes very messy as the number of tasks and components grows. It works
      best with independent teams and delayed processing – when users are not waiting
      for the final results of their actions.
   There is advice from Microsoft and [DEDS] which makes perfect sense: use
choreography for communication between bounded contexts (subdomains) [DDD] but revert
to orchestration (or maybe shared data) inside each context. Indeed, subdomains are likely
to be loosely coupled while most user requests don’t traverse subdomain boundaries –
which kindles hope that their interactions are few and not time-critical. If we follow the
advice, we get Cell-Based Architecture (WSO2 definition), which collects the best of two
worlds: orchestration and/or shared data for strongly coupled parts and choreography
between them.




     By the way, you could have noticed a few odd cases:
     ●​ An Orchestrator in a control system does not run scenarios and its mode of action
         resembles choreography.
     ●​ A choreographed system may use a shared message format, which makes it
         resemble a system with shared data, even though no shared database is present.
     ●​ A shared database may be used to implement messaging for an orchestrated or
         choreographed system, effectively becoming a Middleware.
     That likely means that our distinction between the modes of communication is a bit
artificial and there exists a yet unknown deeper model to look for.
               Part 2. Basic metapatterns
   Basic metapatterns are both common stand-alone architectures and building blocks for
more complex systems. They include the single-component Monolithic Architecture and the
results of its division along each of the coordinate axes, namely abstractness, subdomain,
and sharding:


   Monolith




    A Monolith is a single-component system, the simplest possible architecture. It is easy to
write but hard to evolve and maintain.
    Includes: Reactor, Proactor, and Half-Sync/Half-Async.


   Shards




    Shards are multiple instances of a Monolith. They are scalable but usually require an
external component for coordination.
    Includes: Shards and Amazon Cells, Replicas, Pool of Stateless Instances, and Create
on Demand.
   Layers




    Layers contain one component per level of abstraction. The layers may vary in
technologies and qualities and scale individually.
    Includes: Layers and Tiers.


   Services




   Services organize a system into subdomains, often resulting in parts of comparable size
which can be assigned to dedicated teams. However, a system of Services is hard to
synchronize or debug.
   Includes: Service-Based Architecture, Modular Monolith (Modulith), Microservices,
Device Drivers, and Actors.


   Pipeline




    A Pipeline is a kind of Services with unidirectional flow. Each service implements a single
step of data processing. The system is flexible but may grow out of control.
    Includes: Pipes and Filters, Choreographed Event-Driven Architecture, and Data Mesh.
   Monolith
   Let’s take a look at the simplest possible metapattern – Monolith – and see what it can
teach us.




   Keep it simple, stupid! If you don’t need a modular design, why bother?
   Known as: Monolith, Monolithic Architecture.
   Structure: A monoblock with no strong internal modularity.
   Type: System topology, the root of the hierarchy of metapatterns.
                     Benefits                                      Drawbacks
Rapid start of development                       Quickly deteriorates with project growth
Easy debugging                                   Hard to develop with multiple teams
Best latency                                     Does not scale
Low resource consumption                         Lacks support for conflicting forces
The system’s state is self-consistent            Any failure crashes the entire system
   References: Big Ball of Mud for a philosophical discussion, my article and [POSA2] for
subtypes of Monolith, Martin Fowler’s discussion on starting development with Monolith,
[MP] for the definition of monolithic hell and a post describing the first-hand experience of it.

    We distance ourselves from the systems architecture’s definition of Monolith as a single
unit of deployment because our main focus lies with the internal structure of systems.
Instead, we will use the old definition of a monolithic application as a cohesive lump of code
which does not contain any discernible components [GoF, POSA1].
    A Monolith is non-modular (not divided by interfaces) along all the structural dimensions.
Its thorough cohesiveness is both its blessing (single-step debugging, system-wide
optimizations, and self-consistent data) and its curse (messy code, no scalability of
development and deployment, zero flexibility).


   Performance
     On one hand, monolithic applications provide perfect opportunities for performance
optimizations as every piece of code is readily accessible from any other. On the other hand,
if the application is stateful, access to the state may limit the performance benefit of using
multiple CPU cores. Furthermore, large Monoliths may become too messy, too complicated,
and too fragile for programmers to identify and implement any non-local optimizations that
could drastically improve performance.

There are many kinds of bottlenecks which limit an application’s performance. As soon as you change your code to
use multiple CPU cores you may find that the program’s throughput is constrained by the speed of your hard drive
or network interface. And when you upgrade those two, you may well hit something more subtle, like OS
interrupts or CPU cache coherence.

    Overall, tiny Monoliths provide the best latency and throughput per CPU core. Larger
performance-critical projects may need to partition the code into Layers or Services so that
any manually optimized part remains small enough to be manageable. Higher throughput is
attainable through distributing the software over multiple computers: Shards employ several
copies of the whole system while a Pipeline may run each step of data processing on a
separate server.


    Dependencies
    Even though a Monolith is a single module, meaning that there are no dependencies
among its parts (in fact, everything depends on everything), it still may depend on some
external components or services which it uses. Those dependencies tend to cause vendor
lock-in or make the software OS- or hardware-dependent. Hexagonal Architecture (including
MVP and MVC) decouples a monolithic system from its dependencies by isolating the latter
behind Adapters.


    Applicability
    Monolith is good for cases which are harmed by the introduction of modularity:
    ●​ Tiny projects. The project is relatively small (below 10 000 lines) and the
       requirements will never change (like when you need to implement an application for
       running a specific mathematical calculation or a library supporting a well-established
       communication protocol).
    ●​ Ultra optimization. You already have a working and thoroughly optimized system, but
       you still need that extra 5% performance improvement achievable through merging
       all the components together.
    ●​ Low latency. If you need ultra low latency for the entire application, any
       asynchronous communication between its modules is not a viable option. Example:
       high-frequency trading.
    ●​ Prototyping. You are writing a prototype in a domain which you are not familiar with,
       and gathering requirements in the process. Chances for a correct initial identification
       of weakly coupled subdomains (to become modules or services) are quite low and it
       is worse to have wrong module boundaries than to use no modules at all. At the later
       stages of the project, when you will know the domain much better and your users will
       have approved the initial implementation, you will be able to split the system into
       components in a much better way, if and when that will be needed. Nevertheless, you
       may already know enough to apply Layers or Hexagonal Architecture which keep the
       business logic monolithic while isolating it from the periphery and third-party libraries.
●​ Quick and dirty. You are out of time and money and need to show your customers
   something right now. There is no time to think, no money to perfect the code, and no
   day after tomorrow.

Monolith should be avoided when we need modules:
●​ Incompatible forces. There are conflicting forces for different subsets of functionality.
   They require splitting the system into (usually asynchronous) components each of
   which is specifically designed to satisfy its own subset of forces. Your main tool is the
   careful selection of technologies and architectures on a per component basis which
   may allow the project to satisfy all the non-functional requirements even if the task
   looks impossible during the initial analysis.
●​ Long-running projects. The project is going to evolve over time and you believe you
   can predict the general direction of the future changes. Modularity brings flexibility
   which you will need for sure.
●​ Larger codebases. The project grows above average size (100 000 lines of code). If
   you don’t split it into smaller components it will descend into a monolithic hell with
   development and debugging slowing down year after year till it reaches terminal
   stage. Slow development is a waste of money, both in salary and in time to market.
●​ Multiple teams. You have multiple teams to work on the project. Inter-team
   communication is hard and error-prone whereas merging several teams together is
   known to greatly reduce the programmers’ productivity (which peaks with teams of 5
   or less members). Explicit interfaces between components will formalize
   interdependencies between the teams, lowering communication overhead.
●​ Fault tolerance. Your domain requires fault tolerance which is next to impossible for
   large monolithic applications.
●​ Resource-limited. Your project is too resource-hungry for commodity hardware. Even
   if you buy the best server for its needs right now, it is going to crave more tomorrow
   (or on the next Black Friday).
●​ Distributed setup. Your project needs to run on multiple hardware devices. One of
   common examples is a web service containing frontend and backend.
Relations




Monolith:
●​ Can be extended with a Proxy, or turned into a Hexagonal Architecture or Plugins.
●​ Yields Layers, Services, or Shards if divided along the abstractness, subdomain, or
   sharding dimensions, respectively. All the known architectures are combinations of
   those three metapatterns.
●​ Is the bird’s-eye view of any architecture.
   Variants by the internal structure
    Monoliths are the atoms to create more complex architectures from, the opaque building
blocks, each of which satisfies a consistent set of forces. Any individual component of a
more complex architecture either is monolithic or encapsulates another architectural pattern,
decomposable into Monoliths, and any architecture looks monolithic to its clients.




     There is a misunderstanding because software architecture inspects the internals of
applications at the level of modules or even classes while systems architecture deals with
distributed systems and operates deployment units which tend to incorporate multiple
modules or even applications. Each branch of the architecture calls its atomic unit a
Monolith, leading to the term sticking both to a module that cannot be subdivided, as in
[GoF] and [POSA1], and to a (sub)system which must be deployed as a whole, as per
present-day literature.
     As we aspire to build a unified classification for both distributed and local systems, we
must treat both kinds of components in the same way, whether they are distributed services,
co-located Actors, or in-process modules. Thus, for the scope of the current book, we will
follow the definition of Monolith from [GoF]: “Tight coupling leads to monolithic systems,
where you can't change or remove a class without understanding and changing many other
classes”. Still, we need to account for a couple of misnomers from systems architecture.


   True Monolith, Big Ball of Mud




    A true Monolith features no clear internal structure. If it has any components, they are so
tightly coupled that the entire thing behaves as a single cohesive module. This is the subject
of the current chapter.
   (inexact) Lambda Monolith, Monolambda, Lambdalith




   A Monolambda or Lambdalith is a dynamic Pool of stateless instances of a system.
Though each instance may contain layers or subdomain modules, the whole is often called a
Monolith because it is deployed as a single unit.


   (misapplied) Layered Monolith




    When they say Layered Monolith [FSA], that refers to a non-distributed application with a
layered structure, which is a proper Layers architecture and will be discussed in the
corresponding chapter. It is called a Monolith for the sole reason that it is not distributed.
Nevertheless, Layers resemble Monolith in many aspects, including easy debugging and the
risk of outgrowing the comfort zone of developers.


   (misapplied) Modular Monolith (Modulith)




    A Modular Monolith (Modulith) [FSA] is a single-process application subdivided into
modules that correspond to subdomains. If the modules communicate via in-process
messaging, the architecture is nearly identical to coarse-grained Actors, thus it is a Monolith
only in name. Modulith is a kind of Services – it supports development by multiple teams and
its asynchronous variant is hard to debug. The relation to Monolith is mostly limited to the
inability to scale individual parts of the system.
   (misapplied) Distributed Monolith




    A Distributed Monolith [MP] is a highly distributed system (usually Service-Oriented
Architecture or Services) where all the components still need to be deployed together
because of their interdependencies. It is said to have the drawbacks of both Monolith (low
fault tolerance and coupled release cycles) and Services (poor debuggability, high latency,
and operational complexity).


   (inexact) Plugins and Hexagonal Architecture




     Plugins and Hexagonal Architecture extend a (sub)system with external components.
These architectures can be applied to a Monolith without drastically changing its properties –
it still remains relatively easy to write and debug but hard to support when it has grown large.
Therefore, we will not currently discuss these modifications, mainly because each of them
has a dedicated chapter.


   Examples
   Let’s take a look inside a Monolith.
   Any software module reacts to incoming events or data and produces outgoing events or
data. But there are a few basic ways to implement that cycle:




   ●​ Reactor runs each request in a separate thread:
      ○​ A single-threaded version is used to serialize access to a hardware device.
      ○​ A multi-threaded Reactor is the simplest backend implementation.
   ●​ Proactor relies on short event handlers to run multiple requests in a single thread.
   ●​ Half-Sync/Half-Async implements coroutines by changing call stacks of a thread.
   ●​ (Re)Actor-with-Extractors passes the whole system through alternating planning and
      execution phases to run lock-free.


   Single-threaded Reactor (one thread, one task)




    In a Reactor [POSA2] a single thread waits for an incoming event, request, or data
packet, processes it with blocking calls to the underlying OS, hardware, and external
dependencies, and returns the result, rinse and repeat.
    That makes sense when the module wraps a hardware component which cannot do
several actions at once, for example, a communication bus or a HDD firmware capable of a
single read or write at any given moment.
   Multi-threaded Reactor (a thread per task)




    A Reactor [POSA2] may employ multiple threads by having a pool of them waiting for a
request or data to arrive. The incoming event activates one of the waiting threads, which
thereby becomes dedicated to processing it, makes several blocking calls and, finally, sends
back a response. When the request processing is complete, the thread returns to the pool of
idle threads to wait for the next event to process.
    This is the default simple & stupid implementation of backend services. Its pitfalls include
contention for shared resources, deadlocks, and high memory consumption by OS-level
threads.


   Proactor (one thread, many tasks)




    In Proactor [POSA2] a single thread processes all of the incoming events, both from the
module’s clients and from the hardware or dependencies which it manages. When an event
is received, the thread goes through a short piece of corresponding business logic (event
handler) which usually does one or more non-blocking actions, such as sending messages
to other components, writing to registers of the managed hardware, or initiating an async I/O.
As soon as the event handler returns, the thread becomes ready to process further events.
As the thread never blocks, it is resource-efficient (does not hold anything for a noticeable
amount of time) and can serve many interleaved tasks.
    This approach is good for real-time systems where thread synchronization is largely
forbidden because of the associated delays and for reactive control applications which
mostly adapt to the environment instead of running pre-programmed scenarios. The
drawback is very poor structure of the code and nightmarish debuggability as any complex
behavior is broken into a swarm of separate event handlers.


   (inexact) Half-Sync/Half-Async (coroutines or fibers)




     Half-Sync/Half-Async [POSA2] originally described the interaction between user space
and kernel threads in operating systems which is not much different from what happens
under the hood in coroutines or fibers. A single thread (or a thread pool with one thread per
CPU core) handles all the incoming events and switches its call stack in the process.
     Every incoming request is allocated a call stack which stores the processing state (local
variables and methods called) of the request. When it needs to access an external
component, the runtime system saves the request’s stack, makes a non-blocking call, and
the executing thread returns to its original stack to wait for any new event to handle while the
request processing stack remains frozen until the action it has initiated completes
asynchronously, raising an event. Then the runtime, upon receiving the event, switches the
execution thread back to the stored request’s stack and continues processing the request
until it completes and its stack is deleted.
     This makes programming and debugging feel as easy as they are with Reactor
(imperative style) while partially retaining the low resource consumption and high
performance of Proactor (reactive paradigm). Coroutines and fibers are used in highly
efficient game engines and databases. Though Half-Sync/Half-Async has two layers (is not
truly monolithic), I believe it belongs next to Reactor and Proactor which make up its upper
and lower halves, respectively.
   The state of the art
    These patterns are not widely recognized and programmers tend to mix them together,
for better or for worse. One is likely to encounter a heavily multithreaded big ball of mud
where some threads serve user requests while others are dedicated to periodic service
routines.
    Moreover, people often call any event-driven service a Reactor, causing confusion
among those who distinguish between the three patterns.


   (inexact) (Re)Actor-with-Extractors (phased processing)




   As a bonus, let’s review an unconventional execution model that fits game development
and other kinds of simulations with many interacting objects.
   We have a long-running system where each simulated object with a complex behavior
depends on the objects around it. Common wisdom proposes two ways to implement it:
   ●​ Actors (asynchronous messaging, reactive programming) – each actor (simulated
       object) runs single-threaded and wakes up only to process incoming messages.
       While processing a message, an actor may change its state and/or send messages
       to other actors. The entire actor’s data is private and there are no synchronous calls
       between the actors. The good thing is that actors are very efficient in highly parallel
       tasks as there are no locks in their code. The bad thing is that actors have no way to
       synchronize their states: you can only request another actor to tell you about its
       state, and its response may become outdated even before you receive it. Also, any
       complex logic that involves multiple actors is fragmented into many event handlers.
   ●​ The opposite approach is to have the simulated objects access each other
      synchronously. This allows for complex logic that depends on states of several
      objects yet gets in trouble with changing the objects’ states from multiple threads:
      you need to protect them with those inefficient locks and you get those dreadful
      deadlocks as the outcome.

     Here we see two bad options to choose from. However, it is the simulated nature of the
system that saves the day: we can stop the world to get off. The objects’ querying each other
and their changing their states neither needs to happen at the same time nor obey the same
rules!
     The simulation runs in steps. Each step consists of two phases:
     ●​ Query phase (extraction) is when the object states are immutable, thus the objects
        can communicate synchronously with no need for locks. In this phase each object
        collects information from its surroundings (other objects), plans its actions and posts
        them as commands to its own message queue. I suppose that objects may also post
        events to each other’s queues in this phase.
     ●​ Command phase (reaction) is when each object executes its planned (queued)
        actions that change its state, but it cannot access other objects.
     Each phase lasts until every object in the system completes its tasks scheduled for that
particular phase. The phase toggle is supervised by a Scheduler which runs the objects on
all the available CPU cores. The entire process resembles the game of Mafia with public
daily conversations and covert nightly actions.

    (Re)Actor-with-Extractors is the perfect example of earning the benefits of two
architectural styles without paying their penalties. It utilizes both the lockless parallelism of
Actors-style shared-nothing and the simplicity of synchronous access in shared-memory by
alternating between those two modes through applying the CQRS principle to the time
dimension.


   Evolutions
    Every architecture has drawbacks and tends to evolve in a variety of ways to address
them as soon as they start causing trouble. Below is a brief summary of common evolutions
of Monolith with more information available in Appendix E.


   Evolutions to Shards
    One of the main drawbacks of the Monolithic Architecture is its lack of scalability – a
single running instance of your system may not be enough to serve all the clients no matter
how many resources you add in. If that is the case, you should consider Shards – multiple
instances of a Monolith. There are following options:
●​ Self-managed Shards – each instance owns a part of the system’s data and may
   communicate with all the other instances (forming a Mesh).




●​ Shards with a Sharding Proxy – each instance owns a part of the system’s data and
   relies on an external component to choose a shard for a client.




●​ A Pool of stateless instances with a Load Balancer and a Shared Repository – any
   instance can process any request, but the shared database or file system limits the
   throughput.
   ●​ A Stateful Instance per client with an external persistent storage – each instance
      owns the data related to its client and runs in a virtual environment (i.e. web browser
      or an Actor Framework).




   Evolutions to Layers
     Another drawback of Monolith is its… er… monolithism. The entire application exposes a
single set of qualities and all its parts (if they ever emerge) are deployed together. However,
life awards flexibility: parts of a system may benefit from being written in varying languages
and styles and deployed with different frequency and amount of testing, sometimes to
specific hardware or end users’ devices. They may need to vary in security and scalability as
well. Enter Layers – a subdivision by the level of abstractness:
     ●​ Most Monoliths can be divided into 3 or 4 layers of different abstractness.




   ●​ It is common to see the database separated from the main application.
   ●​ Proxies (e.g. Firewall, Cache, Reverse Proxy) are common additions to the system.




   ●​ An Orchestrator adds a layer of indirection to make the system’s external API more
      user-friendly.




   Evolutions to Services
   The final major drawback of Monolith is the cohesiveness of its code. The rapid start of
development with Monolith begets a major obstacle as the project grows: every developer
needs to know the entire codebase to be productive while changes made by individual
developers overlap and may break each other. Such distress is usually solved by dividing
the project into modules along subdomain boundaries (which usually match bounded
contexts). However, that requires much work, and good boundaries and APIs are hard to
design, wherefore many organizations prefer a slower iterative transition.
   ●​ A Monolith can be split into Services right away.
   ●​ A feature may be added or a weakly coupled part of the Monolith separated into a
      new service.




   ●​ Some domains allow for sequential data processing best described by Pipelines.




   Evolutions with Plugins
   The last group of evolutions does not really change the monolithic nature of the
application. Instead, its goal is to improve the customizability of the Monolith:
   ●​ Vanilla Plugins is the most direct approach which relies on replaceable bits of logic.
   ●​ Hexagonal Architecture is a subtype of Plugins which is all about isolating the main
      code from any third-party components which it uses.




   ●​ Scripts is a kind of Microkernel – yet another subtype of Plugins – which gives users
      of the system full control over its behavior.




   Summary
    A Monolith is an unstructured application. It is the best architecture for rapid prototyping
by a small team and it usually grants the best performance to costs ratio. However, it does
not scale, lacks any flexibility and becomes unmanageable as the amount of code grows.
    Shards




   Attack of the clones. Solve scalability in the most straightforward manner.
   Known as: Shards, Instances, Replicas [DDS].
   Structure: A set of functionally identical subsystems with little or no intercommunication.
   Type: Implementation.
                   Benefits                                        Drawbacks
Good scalability                                It’s hard to synchronize the whole system’s
                                                state
Good performance                                There is operational effort to deploy or update
                                                multiple components
Improved latency and/or fault tolerance
   References: [POSA3] is dedicated to pooling and resource management; [DDS] reviews
Shards, Replicas, and Stateless Instances; [DDIA] covers sharding and synchronization of
Replicas in depth; Amazon promotes full-system sharding, calling it Cell-Based Architecture.

   Shards are multiple and, in most cases, independent instances of a component or
subsystem which the pattern is applied to. They provide scalability, often redundancy, and
sometimes locality, at the cost of slicing or duplicating the component’s state (writable data),
which obviously does not affect inherently stateless components. Most of this pattern’s
specific evolutions look for a way to coordinate shards at the logic or data level.

There is a sibling metapattern, namely Mesh, in which instances of a component closely communicate among
themselves. The difference between the patterns lies in the strength of interactions: while each shard exists
primarily to serve its clients, a Mesh node’s priority is preserving the Mesh itself from falling prey to entropy,
making the Mesh into a reliable distributed (virtual) layer. Some systems, such as distributed databases, hold the
middle ground – their shards or nodes both intercommunicate intensely and execute a variety of client requests.
   Performance
     A shard retains the performance of the original subsystem (a Monolith in the simplest
case) as long as it runs independently. Any task that involves intershard communication has
its performance degraded by data serialization and network latency. And as soon as multiple
shards need to synchronize their states you find yourself on the horns of a dilemma: accept
the possibility of data inconsistency caused by write conflicts or else kill performance with
distributed transactions [FSA].




    A Shared Repository (or its derivation, the Space-Based Architecture) is a common
solution to let multiple shards access the same dataset. However, it does not solve the
performance vs consistency conflict (which is rooted in the CAP theorem) but only
encapsulates its complexity inside a ready-made third-party component, making your life
easier.


   Dependencies
    You may need to make sure that all the shards are instances of the same version of your
software or at least that their interfaces and contracts are backward- and
forward-compatible.


   Applicability
    A sharded system features properties of the pattern it replicates (a single-component
Monolith, local layered application or distributed Services). Its peculiarities that originate with
the Shards’ scalability, are listed below.

   Shards are good for:
   ●​ High or variable load. You need to scale your service up (and sometimes down). With
      Shards you are not limited to a single server’s CPU and memory.
   ●​ Survival of hardware failures. A bad HDD or failing RAM does not affect your
      business if there is another running instance of your application. Still, make sure that
      your Load Balancer and Internet connection are replicated as well.
   ●​ Improving worst case latency. If your service suffers from latency spikes, you can run
      a few replicas of it in parallel, broadcasting every user request to all of them, and
      returning the fastest response. Adding a single replica turns your p90 into p99.
   ●​ Improving locality. A world-wide business optimizes latency and costs by deploying
      an instance of its software to a local data center in every region of interest. Web and
      mobile applications that run on client devices are prominent examples of sharding
      hidden in plain sight.
   ●​ Canary Release. It is possible to deploy an instance of your application featuring new
      code along with the old, stable instances. That tests the update in production.

   Shards’ weak point is:
   ●​ Shared data. If multiple instances of your application need to modify the same
      dataset, that means that none of them properly owns the data, thus you have to rely
      on an external component (a data layer, implying Layers and Space-Based
      Architecture or another kind of Shared Repository).


   Relations




   Shards:
   ●​ Applies to a Monolith or any kind of subsystem.
   ●​ Can be extended with Middleware, Shared Repository, Proxies or Orchestrator.
   ●​ Is the foundation for Mesh.


   Variants by isolation
   There are intermediate steps between a single-threaded component and distributed
Shards which gradually augment the pros and cons of having multiple instances of a
subsystem:


   Multithreading
    The first and very common advance towards scaling a component is running multiple
execution threads. That attempts to utilize all the available CPU cores or memory bandwidth
but requires protecting the data from simultaneous access from several threads, which in
turn may cause deadlocks.
                    Benefits                                     Drawbacks
Limited scalability                             More complex data access
   Multiple processes
   The next stage is running several (usually single-threaded) instances of the component
on the same system. If one of them crashes, others survive. However, sharing data among
them and debugging multi-instance scenarios becomes non-trivial.
                    Benefits                                   Drawbacks
Limited scalability                          Non-trivial shared data access
Software fault isolation                     Troublesome multi-instance debugging


   Distributed instances
    Finally, instances of the subsystem may be distributed over a network to achieve nearly
unlimited scalability and fault tolerance by sacrificing the consistency of the whole system’s
state.
                     Benefits                                     Drawbacks
Full scalability                                No shared data access
Full fault isolation                            Hard multi-instance debugging
                                                No good way to synchronize states of the
                                                instances


   Examples
    Sharding can often be transparently applied to individual components of data processing
systems. That does not hold for control systems which make centralized decisions based on
the modeled system’s state, which must be accessible as a whole, thus the main business
logic that owns the model (last known state of the system) cannot be sharded.
    Many kinds of Shards require an external coordinating component (Load Balancer) to
assign tasks to the individual instances. In some cases the coordinator may be implicit, e.g.
an OS socket or scheduler. In others it may be replicated and co-located with each client (as
an Ambassador).
    Shards usually don’t communicate with each other directly. The common exception is
Mesh which includes distributed databases and actor systems that explicitly rely on
communication between the instances.

   There are several subtypes of sharding that differ in the way they handle state:
   ●​ Shards or Partitions are long-lived service instances which own unique subsets of the
      system’s data.
   ●​ Replicas are also long-lived but all of them hold copies of the same dataset.
   ●​ Stateless Instances reset their state after handling a request.
   ●​ Actors are stateful but exist only for the duration of a client’s session.
  Persistent slice: Sharding, Shards, Partitions, Multitenancy, Cells
(Amazon definition)




    Shards [DDS] own non-overlapping slices of the system’s state. For example, a sharded
phonebook (or DNS) would use one shard for all contacts with initial “A”, another shard for
contacts with initial “B”, and so on (in reality they use hashes [DDIA]). A large wiki or forum
may run several servers, each storing a subset of the articles. This is proper sharding, which
is also called partitioning [DDIA] in the world of databases.

Names are not evenly distributed across the letters of the alphabet. Many names start with A but few start with
Q. If we use the first letter of a user’s name to assign them to a shard, the shard that serves users whose names
start with A will be much more loaded than the one responsible for the letter Q. Therefore, real-world systems
rely on hashing [DDIA] – calculation of a checksum of the user’s name which yields a seemingly random number.
Then we divide the checksum by the total number of shards we have and use the remainder as the id of the shard
that has the user’s data. For example, CRC16(“Bender”) = 52722. If we have 10 shards, Bender goes to (52722 %
10 = 2) the 3rd one.

    Another use of Shards is when a service provider allocates a whole shard to each of its
clients to grant them data isolation, stable performance, and security. This approach is
contrasted against a cheaper option of Multitenancy where several client organizations
(tenants) share a shard. In that case different shards may be customized to vary in
functionality, available resources, and SLA to provide better service to higher-paying tenants.
    Cells, according to the Amazon terminology, are copies of a whole system deployed to
several data centers, each serving local users. The locality improves latency and saves on
Internet traffic while having multiple instances of the system up and running provides
availability. The downside of this approach is its complexity and the amount of global traffic
needed to keep the Cells in sync.

    It usually takes a stand-alone Sharding Proxy – a kind of Load Balancer – to route a
client’s requests to the shard that owns its data. However, there are other options [DDIA]:
    ●​ The Sharding Proxy may be deployed to each client as a client-side Ambassador to
         avoid the extra network hop. This approach requires a means for keeping the
         Ambassadors up-to-date with your system’s code.
    ●​ You can publish your sharding function [DDS] and the number of shards in your
       public API to let your clients choose which shard to access without your help. That
       may work for internal clients implemented by your own or a neighbor team.
    ●​ Finally, each shard may be able to forward client requests to any other shard –
       making each shard into a kind of Sharding Proxy and an entry point into the resulting
       Mesh. If your client accesses a wrong shard, the request is still served, though a little
       slower, through being forwarded between the shards [DDIA].
    Sharding solves scaling of an application both in regard to the number of its clients and
to the size of its data. However, it works well only if each client’s data is independent from
other clients. Moreover, if one of the shards crashes, the information it owns becomes
unavailable unless replication (see below) has been set up as well.


   Persistent copy: Replica




     Replicas [DDS] are identical copies of a stateful (sub)system. Replication improves the
system’s throughput (as each replica serves client requests) and its stability (as a fault in
one replica does not affect others which may quickly take up the failed replica’s clients).
Replicas may also be used to improve tail latency through Request Hedging: each request is
sent to several replicas in parallel and the first response received is returned to the client.
Mission-critical hardware runs as three copies and relies on majority voting for computation
results.
     The hard part comes from the need to keep the replicas’ data in sync. The ordinary way
is to let the replicas talk to each other on each data update. If the communication is
synchronous that may greatly slow down the processing of requests, yet if it is asynchronous
the system suffers data conflicts when multiple clients change the same value
simultaneously. Synchronization code is quite complex, thus you will likely use a ready-made
Space-Based Architecture framework instead of writing one of your own.
     Another option found in the field is keeping the replicas only loosely identical. That
happens when isolated cache servers make a Caching Layer. As clients tend to send similar
requests, the data inside each cache is more or less the same by the law of large numbers.
     And if your traffic is read-heavy, you may turn to Polyglot Persistence by segregating
your replicas into the roles of a fully-functional leader [DDIA] and derived, read-only
followers. The followers serve only the read requests while the leader processes the write
requests which make it update its data and broadcast the changes to all its followers. And if
the leader dies, one of its followers is elected to become a new leader. As a refinement of
this idea, the code of the service itself may be separated into write (command) and read
(query) services (see Command Query Responsibility Segregation aka CQRS).
    Finally, you can mix sharding and replication to make sure that the data of each shard is
replicated, either in whole among identical components [DDS] or piecemeal all over the
system [DDIA]. That achieves fault tolerance for volumes of data too large to store
unsharded.


  Stateless: Pool, Instances, Replicated Load-Balanced Services, Work
Queue, Lambdas




     A predefined number (pool [POSA3]) of instances (workers) is created during the
initialization of the system (sometimes called a Work Queue [DDS]). When the system
receives a task, a Load Balancer assigns it to one of the idle instances, called Replicated
Load-Balanced Services [DDS], from the pool. As soon as the instance finishes processing
its task it returns to the pool and its state is reset. A well-known example of this pattern is
FastCGI.
     This approach allows for rapid allocation of a worker to any incoming task, but it uses a
lot of resources even when there are no requests to serve, yet the system may still be
overwhelmed at peak load. Moreover, a Shared Repository (database or file storage) is
usually involved for the sake of persistence, further limiting the pattern’s scalability.
     Many cloud services implement dynamic pools, the number of instances (lambdas)
growing and shrinking according to the overall load: if all the current instances are busy
serving user requests, new instances are created and added to the pool. If some of the
instances are idle for a while, they are destroyed. Dynamic pooling is often implemented
through Mesh, as in Microservices or Space-Based Architecture.
   Temporary state: Create on Demand, Actors




    An instance is created for supporting an incoming client session and is destroyed when
the session is closed. Upon creation it is initialized with all the client-related data which
makes the instance able to interact with its client without much help from the backend.
Examples include web applications that run in users’ browsers and user-dedicated actors in
backends of instant messengers.
    This approach provides responsiveness, perfect elasticity, and flexibility of deployment at
the cost of slower session establishment and it usually relies on an external shared layer for
persistence: instances of a frontend are initialized from and send their updates to a backend
which itself uses a database.


   Evolutions
   There are two kinds of evolutions for Shards: those intrinsic to the component sharded
and those specific to the Shards pattern. All of them are summarized below while Appendix
E provides more details on the second kind.
   Evolutions of a sharded monolith
   When Shards are applied to a single component, which is a Monolith, the resulting
(sub)system follows most of the evolutions of Monolith:
   ●​ Layers allow for the parts of the system to differ in qualities, technologies, and
       deployment. Various third-party components can be integrated and the code
       becomes better structured.
   ●​ Services or Pipeline help to distribute the work among multiple teams and may
       decrease the project’s complexity if the division results in loosely coupled
       components.
   ●​ Plugins and its subtypes, namely Hexagonal Architecture and Scripts, make the
       system more adaptable.




    There is a benefit of such transformations which is important in the context of Shards: in
many cases the resulting components can be scaled independently, arranging for a better
resource utilization by the system when compared to scaling a Monolith. However, scaling
individual services usually requires a Load Balancer or Middleware to distribute requests
among the scaled instances.


   Evolutions that share data
   The issue peculiar to Shards is that of coordinating deployed instances, especially if their
data becomes coupled. The most direct solution is to let every instance access the shared
data:
●​ If the whole dataset needs to be shared, it can be split into a Shared Repository
   layer.




●​ If data collisions are tolerated, Space-Based Architecture promises low latency and
   dynamic scalability.




●​ If a part of the system’s data becomes coupled, only that part can be moved to a
   Shared Repository, making each instance manage two stores of data: private and
   shared.




●​ Another possible option is to split a service that owns the coupled data and is always
   deployed as a single instance. The remaining parts of the system become coupled to
   that service, not to each other.
Evolutions that share logic
Other cases are better solved by extracting the logic that couples the shards:
●​ Splitting a service (as discussed above) yields a component that represents both
   shared data and shared logic.
●​ Adding a Middleware lets the shards communicate with each other without
   maintaining direct connections. It also may do housekeeping: error recovery,
   replication, and scaling.




●​ A Sharding Proxy hides the shards from the system’s clients.




●​ An Orchestrator calls multiple shards to serve a user request. That relieves the
   shards of the need to coordinate their states and actions by themselves.
   Summary
    Shards are multiple instances of a component or subsystem which is thus made scalable
and more fault tolerant. Sharding does not change the nature of the component it applies to
and it usually relies on a Load Balancer or Middleware to manage the instances it spawns.
Its main weakness appears when the shards need to intercommunicate, often to the end of
synchronizing their data.
   Layers




    Yet another layer of indirection. Separate business logic from implementation details.
    Known as: Layers [POSA1, POSA4], Layered Architecture [SAP, FSA, LDDD], Multitier
Architecture, and N-tier Architecture [LDDD].
    Structure: A component per level of abstractness.
    Type: System topology, implementation.
                    Benefits                                       Drawbacks
Rapid start for development                      Quickly deteriorates as the project grows
Easy debugging                                   Hard to develop with more than a few teams
Good performance                                 Does not solve force conflicts between
                                                 subdomains
Development teams may specialize                 Does not support aggressive optimizations
Business logic is encapsulated
Allows for the resolution of conflicting forces,
including the use of specialized technologies
Deployment to dedicated hardware
Layers with no business logic are reusable
    References: [POSA1] and [FSA] discuss layered software in depth; [DDD] promotes the
layered style; most of the architectures in Herberto Graça’s Software Architecture Chronicles
are layered. The Wiki has a reasonably good article.

    Layering a system creates interfaces between its levels of abstractness (high-level use
cases, lower-level domain logic, and infrastructure) while also retaining monolithic
cohesiveness within each of the levels. That allows both for easy debugging inside each
individual layer (no need to jump into another programming language or re-attach the
debugger to a remote server) and enough flexibility to have a dedicated development team,
tools, deployment, and scaling policies for each layer. Though layered code is slightly better
than that of Monolith, thanks to the separation of concerns, one of the upper (business logic)
layers may nonetheless grow too large for efficient development.
    Splitting a system into layers tends to resolve conflicts of forces between its abstract and
highly optimized parts: the top-level business logic changes rapidly and does not require
much optimization (as its methods are called infrequently), thus it can be written in a
high-level programming language. In contrast, infrastructure, which is called thousands of
times per second, has stable workflows and interfaces but must be thoroughly optimized and
extremely well tested.
    Many patterns have one or more of their layers split into subdomains, resulting in a layer
of services. That causes no penalties as long as the services are completely independent
(when the original layer had zero coupling between its subdomains), which happens if each
of the services deals with a separate subset of requests (as in Backends for Frontends) or is
choreographed by an upper layer (as in Polyglot Persistence, Hexagonal Architecture, or
Hierarchy) which boils down to the same “separate subset of subrequests” under the hood.
However, if the services which form a layer need to intercommunicate, you immediately get a
whole set of troubles with debugging, sharing data, and performance characteristic of the
Services architecture.




Thanks to its substantial benefits and minor drawbacks, and the many evolutions it supports, Layers became the
default architecture for starting new projects.

    Performance
    The performance of a layered system is shaped by two factors:
    ●​ Communication between layers is slower than within a layer. Components of a layer
       may access each other’s data directly, while accessing another layer involves data
       transformation (as interfaces tend to operate generic data structures), serialization,
       and often IPC or networking.
    ●​ The frequency and granularity of events or actions increases as we move from the
       upper more abstract layers to lower-level components that interface an OS or
       hardware.

An ideal component should be replaceable and reusable. As soon as a component exposes details of its
implementation, such as workflows or data types, in its interface, it becomes incompatible with other possible
implementations, and its interface may even see major changes as the related internals of the component evolve.
Therefore, well-behaving components tend to have their interfaces written in most generic terms, which requires
inputs to be transformed to their internal formats and thus penalizes performance.
   There is a number of optimizations to reduce interlayer calls:




    Caching: an upper layer tends to model (cache last known state of) the layers below it.
This way it can behave as if it knew the state of the whole system without querying the
actual state from the hardware present at the bottom of the system’s stack of layers. Such
an approach is universal for control software. For example, a network monitoring suite
shows you the last known state of all the components it observes without actually querying
them – it is subscribed to various notifications and remembers what and when each device
has previously reported.




    Aggregation: a lower layer collects multiple events before notifying the layer above it to
avoid being overly chatty. An example is an IIoT field gateway that collects data from all the
sensors in the building and sends it in a single report to the server. Or consider a data
transfer over a network where a low-level driver collects multiple data packets that come
from the hardware and sends an acknowledgement for each of them while waiting for a
datagram or file transfer to complete. It notifies its client software only once when all the data
has been collected and its integrity confirmed.




    Batching: an upper layer forms a queue of commands and sends it as a single job to the
layer below it. This takes place in drivers for complex low-level hardware, like printers, or in
database access as stored procedures. [POSA4] describes variants of this approach as the
Combined Method, Enumeration Method, and Batch Method patterns. Programming
languages and frameworks may implement foreach and MapReduce which allow for a single
command to operate on multiple pieces of data.




    Strategy injection: an upper layer installs an event handler (hook or Ambassador Plugin)
into the lower layer. The goal is for the hook to do basic pre-processing, filtering,
aggregation, and decision making to process the majority of events autonomously while
escalating to the upper layer in exceptional or important cases. That may help in such
time-critical domains as high-frequency trading.

   Layers can be scaled independently, as exemplified by common web applications that
comprise a highly scalable and resource-consuming frontend, somewhat scalable backend,
and unscalable data layer. Another example is an OS (lower layer) that runs multiple user
applications (upper layer).


   Dependencies
    Usually an upper layer depends on the API (application programming interface) of the
layer directly below it. That makes sense as the lower the layer is, the more stable it tends to
be: a user-facing software gets updated on a daily or weekly basis while hardware drivers
may not change for years. As every update of a component may destabilize other
components that depend on it, it is much more preferable for a quickly evolving component
to depend on others instead of the other way round.

    Some domains, including embedded systems and telecom, require their lower layers to
be polymorphic as they deal with varied hardware or communication protocols. In that case
an upper layer (e.g. OS kernel) defines a service provider interface (SPI) which is
implemented by every variant of the lower layer (e.g. a device driver). That allows for a
single implementation of the upper layer to be interoperable with any subclass of the lower
layer. Such an approach enables Plugins, Microkernel, and Hexagonal Architecture.
    There may also be an Adapter layer between your system’s SPI and an external API. It is
called Anticorruption Layer [DDD], Database Abstraction Layer / Database Access Layer
[POSA4] / Data Mapper [PEAA], OS Abstraction Layer, or Platform Abstraction Layer /
Hardware Abstraction Layer, depending on what kind of component it adapts.




     A layer can be closed (strict) or open (relaxed). A layer above a closed layer depends
only on the closed layer right below it – it does not see through it. Conversely, a layer above
an open layer may depend on both the open layer and the layer below it – the open layer is
transparent. That helps keep a layer which encapsulates only one or two subdomains small:
if such a layer were closed, it would have to copy much of the interface of the layer below it
just to pass the incoming requests which it does not know how to handle through to the layer
below. The size optimization of open layers has a cost: the team that works on the layer
above an open layer needs to learn APIs of both layers below it, which may even differ in
their terminologies.
    If you ever need to scale (run multiple instances of) a layer, you may notice that a layer
which sends requests naturally supports multiple instances, either through the use of
communication channels or with the instance address being appended to each request so
that its destination layer knows where to send the response. On the other hand, if there are
multiple instances of a layer you call into, you need a kind of Load Balancer to dispatch
requests among the instances.




   Applicability
   Layers are good for:
   ●​ Small and medium-sized projects. Separating the business logic from the low-level
      code should be enough to work comfortably on codebases below 100 000 lines in
      size.
   ●​ Specialized teams. You can have a team per layer: some people, who are proficient
      in optimization, work on the highly loaded infrastructure, while others talk to the
      customers and write the business logic.
   ●​ Deployment to a specific hardware. Frontend instances run on client devices, a
      backend needs much RAM, the data layer demands a large HDD and security. There
      is no way to unite them into a single generic component.
   ●​ Flexible scaling. It is common to have hundreds or thousands of frontend instances
      being served by several backend processes that use a single database.
   ●​ Real-time systems. Hardware components and network events often need the
      software to respond within a set time limit. This is achievable by separating the
      time-critical code from normal priority calculations. See Hexagonal Architecture,
      Microkernel, and Hierarchy for improved solutions.

   Layers are bad for:
   ●​ Large projects. You are still going to enter monolithic hell [MP] much sooner than
      your project will reach 1 000 000 lines of code.
   ●​ Low-latency decision making. If your business logic needs to be applied in real time,
      you cannot tolerate the extra latency caused by the interlayer communication.
   Relations




   Layers:
   ●​ Can be applied to the internals of any component, for example, layering Services
      results in Layered Services.
   ●​ Can be altered by Plugins or extended with a Proxy, Orchestrator, and/or Shared
      Repository which would become an extra layer.
   ●​ Can be implemented by Services yielding layers of services present in Sandwich,
      Service-Oriented Architecture, Backends for Frontends, and Polyglot Persistence.
   ●​ May be closely related to Hexagonal Architecture.
   ●​ A layer often serves as a Proxy, Orchestrator, and/or (Shared) Repository, see
      below.


   Variants by isolation
    There are several grades of layer isolation between unstructured Monolith and
distributed Tiers. All of them are widely used in practice: each step adds its specific benefits
and drawbacks to those of the previous stages until at some point it makes more sense to
reject the next deal because its cons are too inconvenient for you.


   Synchronous layers, Layered Monolith
     First you separate the high-level logic from low-level implementation details. Then draw
interfaces between them. The layers will still call each other directly, but at least the code
has been sorted out into some kind of structure, and you can now have two or three
dedicated teams, one per layer. The cost is quite low – it is that the newly created interfaces
will stand in the way of aggressive performance optimization.
                    Benefits                                      Drawbacks
Structured code                                 Lost opportunities for interlayer optimization
Two or three teams
   Asynchronous layers
     The next step you may decide to take could be to isolate the layers’ execution threads
and data. The layers will communicate only through in-process messages, which are slower
than direct calls and harder to debug, but now each layer can run at its own pace – a must
for interactive systems.
                     Benefits                                  Drawbacks
Structured code                              No opportunities for interlayer optimization
Two or three teams                           Some troubles with debugging
The layers may differ in latency


   A process per layer
    Next, you may run each layer in a separate process. You have to devise an efficient
means of communication between them, but now the layers may differ in technologies,
security, frequency of deployment, and even stability – the crash of one layer does not
directly impact any of the others. Moreover, you may scale each layer to make good use of
the available CPU cores. However, you will pay through even harder debugging, lower
performance, and you will have to take care of error recovery, because if one of the
components crashes, the others are likely to remain in an inconsistent state.
                    Benefits                                     Drawbacks
Structured code                                No opportunities for interlayer optimization
Two or three teams                             Troublesome debugging
The layers may differ in latency               Some performance penalty
The layers may differ in technologies          Error recovery must be addressed
The layers are deployed independently
Software security isolation
Software fault isolation
Limited scalability


   Distributed Tiers
    Finally, you may separate the hardware which the processes run on – going all out for
distribution. This allows you to fine-tune the resources available for each layer, run parts of
the system close to its clients, and physically isolate the most secure components, with your
scalability limited only by your budget. The price is paid in latency and debugging
experience.
                     Benefits                                     Drawbacks
Structured code                                 No opportunities for interlayer optimization
Two or three teams                              Even worse debugging
The layers may differ in latency                Definite performance penalty
The layers may differ in technologies           Error recovery must be addressed
The layers are deployed independently
Full security isolation
Full fault isolation
Full scalability
Layers vary in hardware setup
Deployment close to clients
   Variants of layer roles
    Though the structure of every software system is unique, there is a common set of roles
or functions that need to be covered by its code. It is generally accepted that a piece of code
should do one thing, and do it well, which often makes the code written to support the same
kind of functionality stick together and end up in a dedicated layer of a system. That also
helps your teams specialize and keeps their cognitive load low by limiting the amount of
code they deal with, which allows for high productivity.
    That clarity of design, which separates technically different pieces, is opposed by a host
of more pragmatic forces that compel you to keep your code together:
    ●​ Performance can be easily optimized inside a component, while any communication
        between components will likely be much slower.
    ●​ If many distinct workflows traverse a set of components, those components require
        large interfaces which take much effort to design, implement, and support. You may
        end up spending more time maintaining your perfect architecture than writing the
        business logic which earns money for the company.
    ●​ The more components you have, the harder it is to deploy them and keep them
        consistent, not to mention error recovery. Moreover, as the number of system
        components increases, the big picture becomes elusive, and soon there is nobody
        who knows how to change the system if need arises.
   Balancing the cohesers and decouplers listed above usually results in coarse-grained
system components each of which covers several concerns, with some real-world system
compositions shown in the Examples section later in this chapter. However, first we need to
see which kinds of roles a system layer may incorporate:




   Interface (API or UI)
    If a system serves a human user or remote client software, there is a part of it, called an
interface, that deals with communication and translation between the system’s internal data
model and one convenient for its clients.
    As an interface represents the system to its clients, it is a kind of Proxy by definition
[GoF]. If the client is another software system, the interface is called an Application
Programming Interface (API) and is likely to be implemented by a Gateway which will
receive a message through a well-known protocol, check its correctness and authenticity of
the sender, and forward the message’s payload to a layer below it. In most cases it will also
send response and notification messages by executing the converse tasks: translation from
the system’s internal data format to something more convenient for its clients and sending
the resulting message over a network protocol.
    When a system interacts with a human, it exposes another kind of interface –
Human-Machine Interface (HMI) or User Interface (UI). The basics of its action are similar to
the case of software-to-software interaction described above save that humans prefer visual
or textual information instead of a highly structured Internet protocol.
   Another, less common kind of interface is called Service Provider Interface (SPI). It is
declared by a system that relies on an external component and is implemented by that
component’s authors to make it pluggable into the system. SPIs are in use by Plugins and
Microkernel architectures, with device drivers being the best known example of pluggable
components.

   There are also other kinds of Proxies which adapt a system to foreign interfaces:
   ●​ An Anticorruption Layer or Open Host Service translates between two software
      subsystems to loosen dependencies between them.
   ●​ A Hardware Abstraction Layer or Operating System Abstraction Layer stands
      between a system and an underlying hardware or OS, respectively, to make the
      system portable.




    A Proxy that implements an interface may reside in a dedicated layer (and there may be
multiple Proxies stacked together, for example, a Gateway behind a Firewall) or be merged
with a neighboring layer: for example, an API Gateway fills the roles of both interface and
application.
    An interface layer can contain multiple components (services, modules, or high-level
classes) when the system below it supports several kinds of clients: a bank is likely to
provide a web interface, a mobile application, and a SWIFT endpoint. See Backends for
Frontends for a detailed description.




   Application (use cases or integration)
    The application determines what a system does. If it faces clients, the application runs
client commands, called use cases, by executing chains of calls to its model which knows
how to do simple actions – the building blocks from which a use case is composed.
    For example, to transfer money between accounts, the application asks the model to:
    ●​ Verify that the client is the owner of the account to be charged.
    ●​ Calculate the bank’s fee for the transfer.
    ●​ Subtract the amount to be transferred and the fee from the client’s account.
    ●​ Add the fee to the bank’s account.
    ●​ Tell the recipient’s bank to add the transferred amount to the target account.
    It is also responsible for dealing with any error that may occur in the process. For
example, if the target account does not exist or is blocked, the application will need to both
refund the client’s account and return a meaningful error message in the client’s preferred
language.

    Another kind of software, called control systems, is written to supervise hardware or
software entities. In that case there are no client requests or use cases – instead, the system
reacts to signals from the components controlled. It is the application layer which is
responsible for the system’s behavior: if a smoke sensor detects fire, the application tells an
alarm to sound. This role is called integration – the system acts as a living organism, all its
parts orderly moving in response to a stimulus perceived by its senses.

     When an application resides in a dedicated layer, it is called an Orchestrator. Like the
interface layer, the application layer may also contain multiple components: the bank will
likely have distinct applications for its clients and for its managers. The corresponding
pattern is also called Backends for Frontends (there is little distinction between Proxies and
Orchestrators in that topology).
     Some systems lack the application role – they are structured as Pipelines, so that
whatever enters one end of the system passes through all its components and pops out,
digested, at the other end. In that case it is the very structure of the system – the
connections between its components – that drive its workflow.




   Domain (business rules or model)
   The domain layer (aka model) models the real-world system which your software
operates or emulates. It contains rules that describe how to do anything that your clients
may want or how the hardware which you control needs to operate.

   Back to the banking example, the domain layer can:
   ●​ Find if an account is valid and who owns it.
   ●​ Calculate a fee.
    ●​ Add money to or subtract it from an account.
    ●​ Transfer money to another bank.
    And it has some tricks up its sleeves to assure that nothing it does about money is ever
lost, even if the network is disconnected or the hardware it runs on fails.

    In most cases the domain layer is the largest one and it is the one which makes your
software valuable for business because it actually does whatever your software is about. It is
also the only layer in which OOP classes may correspond to real-world entities.
    As the largest layer, the domain is often the first among them to be subdivided:
    ●​ The most common way is to partition it into subdomains – loosely coupled subsets of
        your system’s functionality – yielding Services (when other layers are fragmented
        along the same lines or replicated among the subdomain components) or a
        Sandwich.
    ●​ Rare cases allow for hierarchical decomposition where most components blend
        application and domain roles.
    ●​ Last but not least, we can use separate models for making changes (executing
        commands) and for analytics (running queries), giving rise to Command Query
        Responsibility Segregation (CQRS). This makes sense because a command usually
        involves many fields of a single record (database row) while a query runs over select
        rows of all the records – they vary in how they access and treat the data, which is
        why it is common to have a record wrapped into an OOP class in the command
        model, while the query model, if it is not omitted completely, provides for direct
        access to the database.
   Generic code (libraries and utilities)
    Generic code is something not directly related to your business but still used by your
logic: a graph traversal algorithm, an e-mail server, or even a computer vision framework to
identify duplicate user avatars.

    In most cases generic code stays together with the domain-level code which calls it.
However, when the domain layer gets subdivided into services, there emerge multiple
options:
    ●​ If the generic code is not shared, it moves into the service that uses it. See Services.
    ●​ If it needs to be shared, it can be:
       ○​ Extracted into a dedicated service, as in Service-Oriented Architecture.
       ○​ Replicated as a Sidecar attached to every instance of each service that uses it.
       ○​ Copied into the codebases of the services to allow each team to change it
             independently from other teams – see Separate Ways in [DDD].




   Communication (middleware)
    If your system is made of multiple components, they need a way to communicate, which
may be as simple as in-process method calls or as complex as a distributed consensus
protocol. The communication infrastructure, when used consistently throughout a system,
makes a distinct virtual (conjoining separately deployed nodes) system layer, called
Middleware and often implemented with a Mesh.
   Data (persistence)
    Most systems but the simplest Pipelines are stateful – they remember something about
their users or their environment:
    ●​ A backend would usually persist useful facts to a database which makes a dedicated
        persistence layer.
    ●​ A real-time control system does not have the leisure to access anything remote,
        therefore its state is embedded in its domain layer’s memory.
    ●​ Complex distributed frameworks that implement Actors or Space-Based Architecture
        both keep each service’s data inside the service’s memory for fast access and back
        all the changes to a persistent data store to support failure recovery.




   If the persistence layer becomes a system’s performance bottleneck, as it often does,
one of the cures is using several specialized data stores, leading to Polyglot Persistence.




   Operating system and hardware
     All software always runs on hardware and usually relies on an operating system (OS) for
file and network access and memory management. Even though many modern backends
don’t care about such low-level details and omit them on their diagrams, embedded or
systems software communicates with its OS or hardware directly, making the corresponding
components indispensable parts of its topology.
   Integrating multiple pieces of hardware into an intelligently behaving system is usually
what control software is written for. Such systems often follow the Pedestal, Actors, or
Hierarchy architectures.




   Examples
   The notion of layering seems to be so natural to our minds that most known architectures
are layered to an extent. Not surprisingly, there are several approaches to assigning
functionality to and naming the layers:
   ●​ ECB distinguishes a client-facing layer, use cases and domain logic.
   ●​ DDD adds the infrastructure layer.
   ●​ Tiers are distributed Layers that usually include frontend, backend, and database.
   ●​ Layering of an embedded system often matches its supply chain.
  Entity-Control-Boundary (ECB), Entity-Boundary-Control (EBC),
Boundary-Control-Entity (BCE)




   Entity-Control-Boundary (ECB) or other combinations of these words (EBC and BCE)
designate a system composed of the following layers:
   ●​ Boundary – the layer which interacts with the system’s clients or users. See Proxy.
   ●​ Control – the layer which contains use cases – sequences of actions on the system’s
       internals that should be made to process a client’s request or respond to a user’s
       action. See Orchestrator.
   ●​ Entity – the bulk of the system’s business logic and data.
   A closer look at an ECB system may reveal a finer-grained structure that resembles
Backends for Frontends or Service-Oriented Architecture as each layer is composed of
modules or objects:
   Domain-Driven Design (DDD) Layers




    Domain-Driven Design (DDD), as given in [DDD], is a methodology for enterprise-scale
backend development which extends the more generic Entity-Control-Boundary with a new
Infrastructure layer responsible for communication and persistence roles which don’t exist in
most desktop applications. Its layers are called:
    ●​ Presentation (User Interface) – the user-facing component (frontend, UI). It should be
        highly responsive to the user's input. See Separated Presentation.
    ●​ Application (Integration, Service) – the high-level scenarios which build upon the API
        of the domain layer. It should be easy to change and to deploy. See Orchestrator.
    ●​ Domain (Model, Business Rules) – the bulk of the mid- and low-level business logic.
        It should usually be well-tested and performant.
    ●​ Infrastructure (Utility, Data Access) – the utility components devoid of business logic.
        Their stability and performance is business-critical but updates to their code are rare.

   For example, an online banking system comprises:
   ●​ the presentation layer which is its frontend;
   ●​ the application layer which implements sequences of steps for payment, card to card
      transfer, and viewing a client’s history of transactions;
   ●​ the domain layer with its classes for various kinds of cards and accounts;
   ●​ the infrastructure layer with a database and libraries for encryption and interbank
      communication.
   However, in practice you are much more likely to encounter the derived DDD-style
Hexagonal Architecture than the original DDD Layers.
    Three-Tier Architecture




    Here the focus lies with the distribution of the components over heterogeneous hardware
(Tiers):
    ●​ Presentation (Frontend) tier – a user-facing application which runs on a user’s
         hardware. It is very scalable and responsive, but insecure.
    ●​ Logic (Backend) tier – the business logic which is deployed on the service provider’s
         side. Its scalability is limited mostly by the funding committed, security is good, but
         latency is high.
    ●​ Data (Database) tier – a service provider’s database which runs on a dedicated
         server. It is not scalable yet is very secure.
    In this case the division into layers resolves the conflict between scalability, latency,
security, and cost as discussed in detail in the chapter on distribution.

Tiers don’t map directly to Layers. For example, a protocol support library which is used for communication
between services belongs to the lowest (infrastructure) layer but to the middle (backend) tier. The discrepancy is
rooted in different natures (views of the 4+1 model) of the patterns in question: Layers show the logical
composition (codebase) of the system while Tiers deal with its physical structure (deployment).
   Embedded systems




    Bare metal and micro-OS systems which run on low-end chips use a different
terminology, which is not unified across domains. A generic example involves:
    ●​ Presentation – a UI engine used by the HMI. It may be a third-party library or come
         as a part of the SDK.
    ●​ Human-Machine Interface (HMI aka MMI) – the UI and high-level business logic for
         user scenarios, written by a value-added reseller.
    ●​ Software Development Kit (SDK) – the mid-level business logic and device drivers,
         written by the original equipment manufacturer.
    ●​ Hardware Abstraction Layer (HAL) – the low-level code that hides hardware registers
         to enable code reuse between hardware platforms.
    ●​ Firmware of Hardware Components – usually closed-source binary pre-programmed
         into chips by chipmakers.
    ●​ Hardware itself.
    It is of note that in this approach the layers form strongly coupled pairs. Each pair is
implemented by a separate party of the supply chain, which is an extra force that shapes the
system into layers.
    An example of such a system can be found in an old mobile phone or a digital camera.


   Evolutions
   Layers are not without drawbacks which may force a layered system to evolve. A
summary of such evolutions is given below while more details can be found in Appendix E.


   Evolutions that make more layers
   Not all the layered architectures are equally layered. A Monolith with a Proxy or database
has already stepped into the realm of Layers but is far from reaping all its benefits. Such a
system may continue its course in a few ways that were previously discussed for Monolith:
   ●​ Employing a database (if you don’t have one yet) lets you rely on a thoroughly
       optimized state-of-the-art subsystem for data processing and storage.
   ●​ Proxies are similarly reusable generic modules to be added at will.
   ●​ Implementing an Orchestrator on top of your system may improve programming
      experience and runtime performance for your clients.




   It is also common to:
   ●​ Have the business logic divided into two layers.




   Evolutions that help large projects
    The main drawback (and benefit as well) of Layers is that much or all of the business
logic is kept together in one or two components. That allows for easy debugging and fast
development in the initial stages of the project but slows down and complicates work as the
project grows in size [MP]. The only way for a growing project to survive and continue
evolving at a reasonable speed is to subdivide its business logic into several smaller, thus
less complex, components that match subdomains (bounded contexts [DDD]). There are
several options for such a change, with their applicability depending on the domain:
   ●​ In a Sandwich the middle layer with the main business logic is divided into Services,
      leaving the upper Orchestrator and lower database layers intact for future evolutions.




   ●​ Sometimes the business logic can be represented as a set of directed graphs which
      is known as Event-Driven Architecture.




   ●​ If you are lucky, your domain makes a Top-Down Hierarchy.




   Evolutions that improve performance
    There are several ways to improve the performance of a layered system. One we have
already discussed for Shards:
    ●​ Space-Based Architecture co-locates the data store and business logic and scales
       both dynamically.




   Others are new:
●​ Merging several layers improves latency by eliminating the communication overhead.




●​ Scaling some of the layers may improve throughput.




●​ Polyglot Persistence is the name for using multiple specialized data stores.
   Evolutions to gain flexibility
   The last group of evolutions to consider is about making the system more adaptable. We
have already discussed the following evolutions for Monolith:
   ●​ The behavior of the system may be modified with Plugins.
   ●​ Hexagonal Architecture allows for abstracting the business logic from the
       technologies used in the project.
   ●​ Scripts allow for customization of the system’s logic on a per client basis.




   There is also one new evolution which modifies the upper (orchestration) layer:
   ●​ The orchestration layer may be split into Backends for Frontends to match the
      individual needs of several kinds of clients.




   Summary
    Layered architecture separates the high-level logic from the low-level details. It is
superior for medium-sized projects as it supports rapid development by two or three teams,
is flexible enough to resolve conflicting forces, and provides many options for further
evolution, which will come in handy when the project grows in size and complexity.
    Services




   Divide and conquer. Scale development through decoupling subdomains.
   Known as: Services, Domain Services [FSA and SAHP, but not DDD], Modules [DDD].
   Structure: A component per subdomain.
   Type: System topology.
                  Benefits                                    Drawbacks
Supports large codebases                    Global use cases are hard to debug
Multiple development teams and technologies Poor latency in global use cases
Forces may vary by subdomain                No good way to share state between services
                                            The domain structure should never change
                                            Operational complexity
   References: [FSA] has a chapter on Service-Based Architecture; [MP] is dedicated to
Microservices.

    Splitting a Monolith by subdomain allows for mostly independent properties,
development, and deployment of the resulting components (distributed services or colocated
modules). However, for the system to benefit from the division, its subdomains must be
loosely coupled and, ideally, of comparable size. In that case the partitioning can reduce
complexity of the project’s code by cutting accidental dependencies between the
subdomains. Moreover, if one of the resulting services grows unmanageably large, it can
often be further partitioned by sub-subdomains to form a Cell. This flexibility is paid for
through the complexity and performance of use cases which involve multiple subdomains.
Another issue to remember is that boundaries between services are nearly impossible to
move at later project stages as the services grow to vary in technologies and implementation
styles, thus separation into services assumes perfect practical knowledge of the domain and
relatively stable requirements.

Research shows that when more than five programmers work on the same subject, their performance degrades.
Therefore, if we want our employees to be efficient, they should be grouped into small teams and each team
should be given ownership of a dedicated component.
   Performance
   Interservice communication is relatively slow and resource-consuming, therefore it
should be kept to a minimum.




   The perfect case is when a single service has enough authority to answer a client’s
request or process an event. That case should not be that rare as a service often covers a
whole subdomain while subdomains are expected to be loosely coupled (by definition).
   Worse is when an event starts a chain reaction throughout the system, likely looping
back a response to the original service or changing the target state of another controlled
subsystem.
   In the slowest scenario a service needs to synchronize its state with multiple other
services, usually via locks and distributed transactions.

    Multiple instances of an individual service may be deployed to improve throughput of the
system. However, that will likely need a Middleware or Load Balancer to distribute
interservice requests among the instances and a Shared Repository to store and
synchronize any non-shardable (accessed by several instances) state.


   Dependencies
    When we see a service to request help from other services and then receive the results
(in a confirmation message), that service orchestrates the services it uses. Services often
orchestrate each other because the subdomain a service is dedicated to is not independent
of other subdomains.
     Another way for services to communicate is choreography – when a service sends a
command or publishes a notification and does not expect any response. This is
characteristic of Pipelines which are covered in the next chapter. Right now we should note
that orchestration and choreography may be intermixed, in which case a service depends on
all the services it uses or subscribes to.




    If the system relies on notifications (services publish domain events), it is possible to
avoid interservice queries (pairs of a read request and confirmation with the data retrieved)
by aggregating data from notifications in a CQRS (or materialized) View, which can reside in
memory or in a database. Views can be planted inside every service that needs data owned
by other services or can be gathered into a dedicated Query Service. Though the main goal
of CQRS Views is to resolve distributed joins from databases of multiple services, they also
help remove dependencies in the code of services and optimize out interservice queries,
simplifying APIs and improving performance. Further examples will be discussed in the
chapter on Polyglot Persistence.
     In general, a large service should wrap its dependencies with an Anticorruption Layer,
following the ideas of Hexagonal Architecture. The layer consists of Adapters [GoF] between
the internal domain model of the service and the APIs of the components it uses. The
Adapters isolate the business logic from the external environment, granting that no change
in the interface of an external service or library may ever take much work to support on the
side of the team that writes its own business logic as all the ensuing updates are limited to a
small adapter.




   Applicability
   Services are good for:
   ●​ Large projects. With multiple services developed independently, a project may grow
      well above 1 000 000 lines of code and still be comfortable to work on as every team
      needs to know only the medium-sized component it owns.
   ●​ Specialized teams. Each service would often be written and supported by a
      dedicated team that invests its time in learning its subdomain. This way no one
      needs to have a detailed knowledge of the full set of requirements, which is next to
      impossible in large domains.
   ●​ Varied forces. In systems and embedded programming, components of wildly varying
      behaviors need to be managed. Each of them is controlled by a dedicated service
      (called driver) which adapts to the specifics of the managed subsystem.
   ●​ Flexible scaling. Some services may be under more load than others. It makes sense
      to deploy multiple instances of heavily loaded services.

   Services should be avoided in:
   ●​ Cohesive domains. If everything strongly depends on everything, any attempt to cut
      the knot with interfaces is going to make things worse unless the project is already
      dying because of its huge codebase, in which case you have little to lose.
   ●​ Unfamiliar domains. If you don’t understand the intricacies of the system you are
      going to build, you may misalign the interfaces and, by the time that the mistakes
      come to light, the architecture will be too hard to change [LDDD]. The coupled
      Services you get may actually be worse than a Monolith.
   ●​ Quick start. It takes effort to design good interfaces and contracts for Services and
      managing multiple deployment units is not free of trouble. Debugging will also be an
      issue.
   ●​ Low latency. If the system as a whole needs to react to events in real time, complex
      services should be avoided. Nevertheless, an individual service can provide low
      latency for local use cases (when a single service has enough authority to react to
      the incoming event), wherefore simple non-blocking actors are widely used in control
      software.
    Relations




    ●​ Division by subdomain can be applied to Layers to form Sandwich (partial
       subdivision) or Service-Oriented Architecture (layers of services); to Proxy,
       Orchestrator, or API Gateway to make Backends for Frontends; to a (shared)
       database resulting in Polyglot Persistence.
    ●​ Services can be extended with a Proxy, Orchestrator, Middleware, or Shared
       Repository.
    ●​ Each service can be implemented by Layers (making a layered service), Hexagonal
       Architecture, or a Cell.


    Variants by isolation
   Division by subdomain is so commonplace that no universal terminology has emerged
over the years. Below is my summary, in no way complete, of several ways such systems
can vary. Each section lists the well-known architectures it applies to.

    First and foremost, there are multiple stages between a cohesive Monolith and
distributed Services. You should be careful to stop these incremental changes as soon as
the benefits of the next step (color-coded below) don’t outweigh its drawbacks for your
project.

I review here only the most common options while a few more esoteric architectures are found in Volodymyr
Pavlyshyn’s overview.

    Synchronous modules: Modular Monolith (Modulith)
    The first step to take when designing a large project is the division of its codebase into
loosely coupled modules that match subdomains (bounded contexts [DDD]). If successful,
that parallelizes development to a team per module while the entire application still runs in a
single process, thus it stays easy to debug, the modules can share data, and any crash kills
the whole system (meaning that you don’t need to take care of partial failures). You pay by
establishing boundaries which will not be easy to move in the future.
                    Benefits                                    Drawbacks
Multi-team development                         Subdomain boundaries are settled
  Asynchronous modules: Modular Monolith (Modulith), Embedded
Actors
    The next stage is separating the modules’ execution threads and data. Each module
becomes a kind of actor that communicates with other components through messaging. Now
your modules don’t block each other’s execution and you can replay events at the cost of
nightmarish debugging and no clean way to share data between or synchronize the state of
the components.
                  Benefits                                  Drawbacks
Multi-team development                      Subdomain boundaries are settled
Event replay                                No good way to share data or synchronize
                                            state
Some independence of module qualities       Hard to debug


   Multiple processes
    There is also the option of running system components as separate binaries which lets
them vary in technologies, allows for granular updates, and addresses stability (a web
browser does not stop when one of its tabs crashes). But it adds a whole new dimension of
painful error recovery that includes partially executed scenarios. Moreover, if the
technologies of the components diverge, it is impossible to move code between them.
                    Benefits                                    Drawbacks
Multi-team development                         Subdomain boundaries are frozen
Event replay                                   No good way to share data or synchronize
                                               state
Independence of component qualities and        Hard to debug
technologies
Single-component updates                       Needs error recovery routines
Software fault isolation                       Data inconsistencies after partial crashes
Limited granular scalability


   Distributed runtime: Backend Actors
    Modern distributed runtimes create virtual namespaces that can be deployed on a single
machine or over a network. They may redistribute running components among servers in a
way to minimize network communication and may offer distributed debugging. With Actors, if
one of them crashes, that generates a message to another actor which may decide on how
to handle the error. The convenience of using a runtime has the dark side of vendor lock-in.
                     Benefits                                   Drawbacks
Multi-team development                        Subdomain boundaries are frozen
Event replay                                  No good way to share data or synchronize
                                              state
Independence of component qualities and       Hard to debug
technologies
Single-component updates                      Needs error recovery routines
Full fault isolation                          Data inconsistencies after partial crashes
Full dynamic granular scalability             Vendor lock-in
                                              Moderate communication overhead
                                               Moderate performance overhead caused by
                                               the framework


   Distributed services: Service-Based Architecture, Space-Based
Architecture, Microservices
    Fully autonomous services run on dedicated servers or virtual machines. This way you
employ resources of multiple servers, but the communication between them is both unstable
(requests may be lost, reordered or duplicated) and slow and debugging tends to be very
hard. Mesh-based (Microservices and Space-Based) architectures provide dynamic scaling
under load.
                     Benefits                                  Drawbacks
Multi-team development                        Subdomain boundaries are frozen
Event replay                                  No good way to share data or synchronize
                                              state
Independence of component qualities and       Very hard to debug
technologies
Single-component updates                      Needs error recovery routines
Full fault isolation                          Data inconsistencies after partial crashes
Full (dynamic for Mesh) granular scalability High communication overhead


   Variants by communication
   Services also differ in the way they communicate which influences some of their
properties:


   Direct method calls
    When components run inside the same process and share execution threads, one
component can call another. That is blazingly fast and efficient, but you should take care to
protect the module’s state from simultaneous access by multiple threads (and yes,
deadlocks do happen in practice). Moreover, it is hard to know what the module you call is
going to call in its turn, while you are waiting on it – thus no matter how much you optimize
your code, its performance depends on that of other components, often in subtle ways.


   RPCs and commands (request/confirm pairs)
     If a service calls another service or requests it to act and return results (this is how
method calls are implemented in distributed systems) it has to store the state of the scenario
it is executing for the duration of the call (until the confirmation message is received). That
uses resources: the stored state is kept in RAM and the interruption and resumption of the
execution wastes CPU cycles on context switch and on the resulting cache misses. Blocked
threads are especially heavy while coroutines or fibers are more lightweight but are still not
free.
     Another trouble with distributed systems comes from error recovery: if your component
did not receive a timely response, you don’t know if your request was (or is being, or will be)
executed by its target – and you need to be really careful about possible data corruption if
you retry it and it is executed twice [MP].
If a request is duplicated (as a slow network, overloaded service, or lost confirmation may cause a retry), it is
important to make sure that the second (or parallel) execution of the request does not change the system’s data.
This is achieved either by using idempotent logic (which is based on assignment instead of increasing or
decreasing values in place), or by writing the id of the last processed message to the database (and checking that
the incoming message’s id is greater than the one found in the database) [MP].

   On the bright side, orchestration is human- and debugger-friendly as it keeps
consecutive actions close together in the code. Therefore, synchronous interaction is still the
default mode of communication in many projects.


    Notifications (pub/sub) and shared data
    A service may do its part, then publish a notification or write results to a shared data
store for other services to process, and finally forget about the task as it has completed its
role. Choreography is resource-efficient, but you need to find and read multiple pieces of
code which are spread out over several services to understand or debug the whole use
case.


    (inexact) No communication
    Finally, some kinds of services, namely device drivers and Nanoservices, never
communicate with each other. Strictly speaking, such services don’t make a system –
instead, they are isolated Monoliths which are managed by a higher-level component (OS
kernel for drivers, client or a Gateway for Nanoservices).
    Nevertheless, it is a fun fact that if the services don’t intercommunicate, the main
drawbacks of the Services architecture disappear:
    ●​ There is no slow and error-prone interservice communication (they never
        communicate!).
    ●​ It’s not hard to debug multi-service use cases (there are no such scenarios!).
    ●​ The services don’t corrupt data on crash (there are no distributed transactions).


    Variants by size
    Last but not least, the simplest classification of subdomain-separated components is by
their size:


    Whole subdomain: (Sub-)Domain Services, Macroservices
    Each Domain Service [FSA] (Macroservice) of Service-Based Architecture implements a
whole subdomain. It is the product of the full-time work of a dedicated team. A project is
unlikely to have more than a dozen of such services (in part because the number of top-level
subdomains in any domain is usually limited).


    Part of a subdomain: Microservices
    Microservices enthusiasts estimate the optimal size of a component of their architecture
to be below a month of development by a single team. That allows for a complete rewrite
instead of refactoring in case the requirements change. When a team completes one
microservice it can start working on another, probably related, one while still maintaining its
previous work. A system of Microservices is likely to contain from tens to few hundreds of
them. Some projects will cluster these into Cells.


   Class-like: Actors
    An actor is an object with a message-based interface. They are used correspondingly.
Though the size of an actor may vary, as does the size of an OOP class, it is still very likely
to be written by a single programmer.


   Single function: FaaS, Nanoservices
   A nanoservice is a single function (FaaS [DDS]) usually deployed to a serverless
provider. Nanoservices are used as API method handlers or as building blocks for Pipelines.


   Variants by internal structure
   A service is not necessarily monolithic inside. Because a service is encapsulated from its
users by its interface, it can have any kind of internal structure. The most common cases,
which can be intermixed together, are:
   Monolithic service




    A monolithic service is a service with no definite internal structure, probably small
enough to allow for complete rewrite instead of refactoring – the ideal of proponents of
Microservices. It is simple & stupid to implement but relies on external sources of persistent
data. For example, device drivers and actors usually get their (persisted) configuration
during initialization. A monolithic backend service may receive all the data it needs in
incoming requests, via a query to another service, or by reading it from a Shared Database.


   Hexagonal service




    A hexagonal service has its external dependencies isolated behind vendor-agnostic
interfaces.
    This is a real-world application of Hexagonal Architecture which both ensures that the
business logic does not depend on specific technologies and protects from vendor lock-in. It
is highly recommended for long-lived projects.
   Scaled service




   With scaled services there are multiple instances of a service. In most cases they share
a database (though sometimes the database may be sharded or replicated together with the
service that uses it) and get their requests through a Load Balancer or Sharding Proxy,
making a kind of Sandwich.


   Layered service




   A layered service is divided into layers. This approach is very common both with
backend (micro-)services, where at least the database is separated from the business logic,
and with device drivers in system programming, where hardware-specific low-level interrupt
handlers and register access are separated from the main logic and high-level OS interface.
   Layering provides all of the benefits of the Layers pattern, including support for
conflicting forces, which may manifest, for example, as the ability to deploy the database to a
dedicated server for a backend or as a very low latency in the hardware-facing layer of a
device driver.
   Another benefit comes from the existence of the upper integration layer which may
orchestrate interactions with other services, isolating the lower layers from external
dependencies.
   Cell (WSO2 definition) (service of services), Domain (Uber definition),
Cluster




    When a service is split into a set of subservices, it makes a kind of Hexagonal
Architecture called Cell (WSO2 name), Domain (Uber name), or Cluster [DEDS]. All the
incoming communication passes through a Cell Gateway which encapsulates the Cell from
its environment. Outgoing communication may involve the Cell Gateway or dedicated
Adapters (which constitute an Anticorruption Layer [DDD]) A Cell may deploy its own
Middleware and/or share a database among its components.
    Cell-Based Architecture (according to WSO2, as opposed to Amazon's alias for Shards)
appears when there is a need to recursively split a service, either because it grew too large
or because it makes sense to use several incompatible technologies for its parts. It may also
be applied to group services if there are too many of them in the system.
    Domain-Oriented Microservice Architecture (DOMA) is a more complex SOA-style
layered system of Cells.


   Examples
    Services are ubiquitous among advanced architectures which either build around a layer
of services that contains the bulk of the business logic (see Proxy, Orchestrator, Middleware
and Shared Repository) or use small services as an extension of the main monolithic
component (PlugIns and Hexagonal Architecture). Polyglot Persistence, Backends for
Frontends and Service-Oriented Architecture go all out partitioning the system into
interconnected layers of services. Hierarchy and Mesh often require the services to
implement or use a polymorphic interface to simplify the components that manage them.

   Examples of Services include:
   ●​ Service-Based Architecture with subdomain-sized services which may share a
      database.
   ●​ Highly scalable, and usually smaller, Microservices.
   ●​ Actors that are like classes with asynchronous interfaces.
   ●​ Nanoservices – stand-alone functions deployed to a cloud.
   ●​ Device Drivers that interface hardware components inside an operating system.


   Service-Based Architecture (SBA), Macroservices




   Being the simplest use of Services where each subdomain gets a dedicated component,
a Service-Based Architecture (SBA) [FSA] (aka Macroservices) tends to consist of a few
coarse-grained services, some of which may share a database and thus have little direct
communication. An API Gateway is often present as well, making the SBA into a kind of
Sandwich.


   Microservices




    Microservices [MP, FSA] are usually smaller than components in Service-Based
Architecture and feature multiple services per subdomain with strict decoupling: they never
use a Shared Database and are scaled and deployed independently (and often dynamically).
Even orchestration and distributed transactions (Sagas) are considered to be a smell of bad
design.
    Microservices fit loosely coupled domains with parts which vary drastically in both forces
and technologies. Any attempt to use them for an unfamiliar domain is calling for trouble.
Some authors insist that the “micro-” means that a microservice should not be larger in
scope than a couple of weeks of work for a programming team. That allows rewriting one
from scratch instead of refactoring. Others assert that too high a granularity makes
everything overcomplicated. Such a diversity of opinions may mean that the applicability and
the very definition of Microservices varies from domain to domain.
    This architecture usually relies on a Service Mesh for Middleware where common
functionality, like logging, is implemented in co-located Sidecars. A layer of Orchestrators
(called Integration Microservices) may be present, resulting in Cell-Based Architecture or
Backends for Frontends.
    Dynamically scaled Pools of service instances are common thanks to the elasticity of
hosting in a cloud. Extreme elasticity requires Space-Based Architecture, which puts a
distributed in-memory data store node within each Sidecar.

Some authors distinguish between architectural patterns and architecture styles (architectures) [FSA, MP]. The
difference is similar to that between libraries and frameworks: you use a library or pattern (e.g. division of a
component into Layers or Services) when you think that it will help your needs, but you build your entire system
according to the rules of a framework or style (such as Microservices or Enterprise SOA). This book does not
accent that difference – instead, it boils down styles to combinations of patterns.

    Actors




    An actor is an entity with private data and a public message queue. They are like objects
with the difference that actors communicate only by sending each other asynchronous
messages. The fact that a single execution thread may serve thousands of actors makes
actor systems an extremely lightweight approach to asynchronous programming. As an actor
is usually single-threaded, there is no place for mutexes and deadlocks in the code and it is
possible to replay events. Non-blocking Proactors are often found in real-time systems.

A deadlock happens when several threads in a system wait for each other to release unique resources they have
each taken. As no thread involved in the deadlock can continue its operation, the system cannot complete its
task. A single-threaded actor cannot deadlock because it does not contain multiple threads in the first place.

    Actors have long been used in telephony (which is a domain where real-time
communication meets complex logic and low resources) and with the invention of distributed
runtime environments (e.g. Erlang/OTP or Akka) they expanded to messengers and banking
which need to interconnect millions of users while providing personalized experience and
history for everyone. Every user gets an actor that represents them in the system by
communicating both with other actors (forming a kind of Mesh) and with the user’s client
application(s).
    If we apply a bit of generalization, we can deduce that any server or backend service is
an actor because its data cannot be accessed from outside and asynchronous IP packets
are its only means of communication. Services of Event-Driven Architecture closely match
this definition.
   (inexact) Nanoservices (API layer)




    Though Nanoservices are defined by their size (a single function), not system topology, I
want to mention a specific application from Diego Zanon’s book Building Serverless Web
Applications. That example is interesting because it comprises a single layer of isolated
functions (each providing one API method) which may share functionality by including code
from a common repository. As nanoservices of this kind never interact directly (they rely on a
Shared Database instead) the common drawbacks of Services (poor debugging and high
latency) don’t apply to them.


   (inexact) Device Drivers, Pedestal




     An operating system must run efficiently with an unpredictable combination of hardware
components, any of which can come from different manufacturers. It is impossible to know
all the combinations beforehand. Thus it builds a Pedestal by employing one service (called
driver) per hardware device. A driver adapts a manufacturer- and model-specific hardware
interface to the generic interface of the OS kernel, allowing for the kernel to operate the
hardware it controls without the detailed knowledge of the model. Internally, a driver is
usually layered:
     ●​ The lowest layer, called the Hardware Abstraction Layer (HAL), provides a
        model-independent interface for a whole family of devices from a manufacturer.
    ●​ The next layer of a driver is likely to contain manufacturer-specific algorithms for
        efficient use of the hardware.
    ●​ The third layer, if present, is probably busy with high-level tasks which are common
        for all devices of the given type and may be implemented by the kernel programmers.
    The whole system of kernel, drivers, and user applications comprises the Microkernel
architecture which bridges resource consumers and resource providers. As the drivers don’t
need to coordinate themselves (this is done by the kernel), they don’t really make a system
of Services and thus don’t have the corresponding drawbacks.


   Evolutions
   Services are subject to a wide array of evolutions, just like the other basic metapatterns.
These are summarized below and detailed in Appendix E.


   Evolutions that restructure services
    Services work well when each service matches a subdomain and is developed by a
single team. If those premises change, you’ll need to restructure the services:
    ●​ A new feature request may emerge outside of any of the existing subdomains,
        creating a new service, or a service may grow too large to be developed by a single
        team, calling for division.




   ●​ Two services may become so strongly coupled that they fare better if merged
      together, or the entire system may need to be glued back into a Monolith if the
      domain knowledge changes or if interservice communication strongly degrades
      performance.
   ●​ Alternatively, coupled services may be clustered into co-deployed Cells to reduce
      operational complexity.




   Evolutions that add layers
   The most common modifications of a system of Services involve supplementary
system-wide layers which compensate for the inability of the services to share anything
among themselves:
   ●​ A Middleware tracks all the deployed service instances. It mediates the
      communication between them and may manage their scaling and failure recovery.




   ●​ Sidecars of a Service Mesh make a virtual layer of shared libraries for the
      Microservices it hosts.
●​ A Shared Database simplifies the initial phases of development and interservice
   communication and enables the use of Services in data-centric domains.




●​ Proxies stand between the system and its clients and take care of shared aspects
   that otherwise would need to be implemented by every service.




●​ An Orchestrator is the single place where the high-level logic of all use cases
   resides.




●​ Transforming Services into a Sandwich greatly simplifies their integration.
   Evolutions of individual services
    Each service starts as either a Monolith or as Layers and may undergo the
corresponding evolutions:
    ●​ Layers help to reuse third-party components (e.g. a database), organize the code,
       support conflicting forces, and the upper layer of the service may orchestrate other
       services.
    ●​ Sandwich or Cell subdivide the code into smaller components and allow for the
       deployment of multiple teams.
    ●​ A service may use a Load Balancer or a load balancing Middleware to scale. Its
       instances usually rely on a Shared Database for persistence.
    ●​ Polyglot Persistence or CQRS may be used inside a service to improve the
       performance of its data layer.
    ●​ CQRS Views or a Query Service help reconstruct the state of other services from
       event sourcing.
    ●​ Hexagonal Architecture isolates the business logic of the service from external
       dependencies.
    ●​ Occasionally, Plugins or Scripts are used to customize the behavior of a service.


   Summary
    Services deal with large projects by dividing them into subdomain-aligned components of
smaller sizes which can be handled by dedicated teams. These may vary in technologies
and qualities. However, services have a hard time cooperating in anything, from sharing data
to debugging, and come with an innate performance penalty. There are several options
halfway between Monolith and distributed Services that have milder benefits and drawbacks.
   Pipeline




     Never return. Push your data through a chain of processors.
     Known as: Pipeline [DDS].
     Structure: A component per step of data processing.
     Type: System topology, implementation.
                     Benefits                                    Drawbacks
It is very easy to add or replace components Becomes too complex when the number of
                                               scenarios grows
Multiple development teams and technologies Poor latency
Good scalability                               Significant communication overhead
The components can be reused                   Error handling may be non-trivial
The components can be tested in isolation
     References: Pipes and Filters are defined in [POSA1] and are the foundation for part 3
(Derived Data) of [DDIA]. [DDS] has an overview of all kinds of Pipelines in general while
[FSA] has a chapter on Event-Driven Architecture. [DEDS] is dedicated to Event-Driven
Architecture. The [SAHP] chapter on Data Mesh was written by the pattern’s author. [EIP] is
a whole book about distributed Pipelines.

    Pipeline is a variation of Services with no user sessions [DDS], a unidirectional data flow,
and often a single message type per communication channel (which thus becomes a data
stream). As processed data does not return to the module that requested processing, there
is no common concept of request ownership or high-level (integration, application) business
logic, which is instead defined by the graph of connections between the system’s
components. On the one hand, as all the services involved are equal and know nothing
about each other (their interfaces are often limited to a single entry point), it is very easy to
reshape the overall algorithm. On the other hand, the system lacks the abstractness
dimension, thus any new use case builds a separate pipeline, threatening to turn the
architecture into a mess of thousands of intricately interrelated pieces when the number of
scenarios grows. Moreover, error handling requires dedicated pipelines that roll back
changes to the system’s state which had been committed by the earlier steps of a failed use
case.
   Performance
    Because any task for a pipeline is likely to involve all (or most of, if branched) its steps,
there is no way to optimize away communication. Therefore, latency tends to be high.
However, as pipeline components are often stateless, multiple instances of individual
services or entire pipelines can run in parallel, making Pipeline a highly scalable
architecture.
    Another point to observe is that a local pipeline naturally spreads the load among the
available CPU cores (by using one thread per component) without any explicit locks or
thread synchronization.


   Dependencies
   There are three ways to build communication in a pipeline, each with different
dependencies:
   ●​ Commands make each service depend on the services it sends messages to. It is
      easy to add a new input to such a pipeline.
   ●​ With publish/subscribe each service depends on the services it subscribes to. That
      case favors downstream branching with multiple consumers.
   ●​ Services may share a message schema, in which case all of them depend on it, not
      on each other. That allows for reshuffling the services.




   See the Choreography chapter for a more detailed discussion.


   Applicability
   Pipeline is good for:
   ●​ Experimental algorithms. This architecture allows for the data processing steps both
      to be tested in isolation and connected into complex systems without changing their
      code.
   ●​ Easy scaling. Pipelines tend to evenly saturate all the available CPU cores without
      any need for custom schedulers. Stateless services can run distributed, thus the
      Pipeline’s scalability is limited only by its data channels.
   ●​ Tailoring projects. Many pipeline components are abstract enough to be easily
      reused, greatly reducing the cost of serial development of customized projects once
      the company builds a collection of common reusable services.

   Pipeline does not work for:
   ●​ High number of use cases. The number of components and their interactions is going
      to be roughly proportional to the number of supported use cases and will easily
      overwhelm any developer or architect if new scenarios continue to be added over
      time.
   ●​ Complex use cases. Any conditional logic written as two or three lines of code with
      orchestration is likely to need a separate pipeline and dedicated services with
      choreography. Errors and corner cases are remarkably difficult to handle [FSA].
   ●​ Low latency. Every step of a data packet along its journey between services takes
      time, not in the least because of data serialization. Moreover, the next service in the
      chain may still be busy processing previous data packets or its activation involves the
      OS scheduler.


   Relations
   Pipeline:
   ●​ Is a kind of Services with unidirectional communication which often processes a
      single kind of data records.
   ●​ Is involved in CQRS, Polyglot Persistence with derived databases, and MVC.
   ●​ Can be extended with a Proxy, Middleware, or Shared Repository.


   Variants by scheduling
   A pipeline may be either always active or run once in a while:


   Stream processing, Nearline system
    Stream processing [DDIA] is when the pipeline components (jobs, processors, filters,
services – whatever you prefer to call them) are actively waiting for input and process each
incoming item immediately. This results in near-real-time (nearline) latency [DDIA] but the
pipeline will then always use resources, even when there is nothing for it to process.


   Batch processing, Offline system
    Batch processing [DDIA, DDS] happens when a batch of input items is first collected into
storage, and then the pipeline is run (often on a schedule) to process it. Such a mode of
action is called offline [DDIA] as the processing results are delayed. However, the company
saves on resources because the pipeline is only active for brief periods of time.


   Examples
     Pipelines can be local or distributed, linear or branched (usually trees, but cycles may
happen in practice), they may utilize a feedback engine to keep the throughput of all their
components uniform by slowing down faster steps or scaling out slower ones. In some
systems pipes (channels) or filters (services) persist data. Pipes may store the processed
data in files or databases to enable error recovery and event sourcing. Filters may need to
read or write to a database, which is often shared, if the data processing relies on the
system’s state. Moreover, transferring data through a pipe may be implemented as anything
ranging from a method call on the next filter to a pub/sub framework to polling a database or
file system.
   Such a variety of options enables the use of pipelines in a wide range of domains.
Notwithstanding, there are a few mainstream types of Pipeline architectures:
   ●​ Pipes and Filters for local processing of data streams.
   ●​ Distributed and usually branched Choreographed Event-Driven Architecture.
   ●​ Data Mesh which builds a reporting pipeline for analytical data.
   ●​ Extremely elastic Pipelined Nanoservices.


    Pipes and Filters, Workflow System




    Pipes and Filters [POSA1, POSA4, EIP] usually name a linear local system which
obtains data with its source, passes the data through a chain of filters, connected by pipes,
and outputs it via a sink. The entire pipeline may run as a single process to avoid the
overhead of data serialization. It may range from a Unix shell script which passes file
contents through a series of utilities to a hardware pipeline for image processing in a video
camera. The filters tend to be single-purpose (handling only one type of payload) and nearly
stateless. In some cases a filter may use dedicated hardware (e.g. for encryption or
audio/video processing). The entire pipeline often operates a single data format (Stamp
Coupling).
    Though most commonly a filter waits for data to appear in its input pipe, processes it,
and pushes the result to its output pipe, which allows for multiple filters to run in parallel,
some implementations may let the source push the data through the entire pipeline all the
way through to the sink. In that case either each filter calls the next filter in the line directly or
the sink pulls the data by making direct upstream calls itself [POSA1]. The last two
approaches remove the need for pipes yet are limited to using a single CPU core.
    Workflow [DDIA, DDS] is a more modern name for similar stepwise processing which
often stores intermediate results in a file or database and may run distributed. However, the
same word generally describes the sequence of high-level steps in a use case [PEAA], and
is another name for application or integration logic, therefore we will avoid using “workflow”
as a synonym for “pipeline”.
    Examples: Unix shell pipes, processing of video streams, many types of hardware.
  Choreographed (Broker Topology) Event-Driven Architecture (EDA),
Event Collaboration




    Event-Driven Architecture (EDA) means that the system is built of services which use
events to communicate in a non-blocking way. The idea is similar to the actor model of
telecom and embedded programming. Thus, EDA itself does not define anything about the
structure of the system (except that it is not monolithic).
    In practice, there are two kinds of Event-Driven Architectures:
    ●​ Choreographed / Broker Topology / Event Collaboration [DEDS] – the events are
        notifications (usually via publish/subscribe) and the services form tree-like structures,
        matching our definition of Pipeline.
    ●​ Orchestrated / Mediator Topology / Request-Response Collaboration – the events
        are request/confirmation pairs and usually there is a single entity that drives a use
        case by sending requests and receiving confirmations. Such a system corresponds
        to our Services metapattern with the supervisor being an Orchestrator, discussed in a
        dedicated chapter.

    An ordinary Choreographed Event-Driven Architecture [SAP, FSA, DDS] is built as a set
of subdomain services (similar to those of the parent Services metapattern). Each of the
services subscribes to notifications from other services which it uses as action / data inputs
and produces notifications which other services may rely on. For example, an email service
may subscribe to error notifications from other services in the system to let the users know
about issues that occur while processing their orders. It will also subscribe to the user data
service’s add / edit / delete notifications to keep its user contact database updated.
    This example shows several differences from a typical Pipes and Filters implementation:
    ●​ The system supports multiple use cases (e.g. user registration and order
        processing).
    ●​ A service has several entry points (the email service involves an order error handler
        and user created handler).
    ●​ A notification which a service produces may have many subscribers or no
        subscribers (nobody needs to act on our sending an email to a user).
    Those points translate to difference in structure: while Pipes and Filters is usually a linear
chain of components, EDA entails multiple branched (and sometimes looped) event flow
graphs over a single set of subdomain services.
    Pipelined Event-Driven Architecture (often boosted with event sourcing) works well for
highly loaded systems of moderate size, but larger projects are likely to grow prohibitively
complex graphs of event flows and service dependencies. This architecture’s scalability is
limited by the services’ databases and the pub/sub framework employed.
    Event-Driven Architecture may involve a Gateway as a user-facing event source and sink
and a Middleware for an application-wise pub/sub engine. Front Controller or Stamp
Coupling are used if it is important to know the state of requests that are being processed by
the pipeline.
    Examples: high performance web services.


   Data Mesh




    First and foremost, Data Mesh [LDDD, SAHP] is not a Mesh, but rather a Pipeline. This
architecture applies CQRS on the system level: it separates the interfaces and channels
through which the services change their state (matching commands of CQRS or OLTP) and
the ones used to retrieve their data (similar to queries or OLAP). That results in two
overlapping subsystems, operational and analytical, that share most of their nodes.
    The operational system is an ordinary Microservices or Event-Driven Architecture.
    The analytical system contains Data Product Quanta (DPQ) – services that provide
convenient access (streaming, replaying, and possibly querying) to parts of the system’s
data. The DPQs are assembled into a graph akin to Event-Driven Architecture. There are
three kinds of DPQs [SAHP]:
    ●​ A source-aligned (native) DPQ (sDPQ) is coupled to an operational service and
        streams (or provides queries into) its data. It is likely to be implemented as a
        Reporting Database.
    ●​ An aggregate DPQ (aDPQ) merges and transforms inputs from several sources
        (sDPQs or other aDPQs). It is similar to a Query Service.
    ●​ A fit-for-purpose (custom-made) DPQ (fDPQ) is an end-user (leaf application) of the
        Data Mesh’s data. It may collect a dataset for machine learning or let a business
        analyst do their research. fDPQs tend to be short-lived one-off components.
    There is a pragmatic option to allow an operational service to resort to the analytical
system’s DPQs to query other services’ data instead of messaging them directly or
implementing a CQRS View and subscribing it to events that flow in the operational system.
   Function as a Service (FaaS), Nanoservices (pipelined)




    A nanoservice is literally a function as a service (FaaS) [DDS] – a stateless (thus
perfectly scalable) component whose API comprises a single input method. Nanoservices
run in proprietary cloud Middleware over a Shared Database and are chained into pipelines
dedicated to specific use cases. The code complexity stays low, but as the project grows, the
integration will quickly turn into a nightmare of hundreds or thousands of interconnected
nanoservices.
    Nanoservices are good for rapid development of small elastic (dynamically scalable)
applications. The supported load is limited by the Shared Database, and the project
evolvability is limited by the complexity of scenarios. As any use case is going to involve
many asynchronous steps, latency is not a strong side of Nanoservices.


   Evolutions
    Pipeline inherits its set of evolutions from Services. Filters can be added, split in two,
merged, or replaced. Many systems employ a Middleware (a pub/sub or pipeline
framework), a Shared Repository (which may be a database or a file system), or Proxies.
    There are a couple of pipeline-specific evolutions, with more details provided in Appendix
E:
    ●​ The first service of the Pipeline can be promoted to a Front Controller which tracks
       the status updates for every request it handles.
   ●​ Adding an Orchestrator turns a Pipeline into normal Services. As the high-level
      business logic moves into the orchestration layer, the domain-level filters don’t need
      to interact directly, therefore the inter-filter communication channels disappear and
      the system becomes identical to Orchestrated Services.




   Summary
    A Pipeline represents a data processing algorithm as a sequence of steps. It not only
subdivides the system’s code into smaller components but is also very flexible: its parts are
easy to add, remove, or replace. Several use cases can be built over the same set of
services. Scalability is good. Event replay helps with debugging. However, this architecture
lacks support for complex scenarios and error handling which limits it to smaller domains
with a few use cases.
           Part 3. Extension metapatterns
   These patterns extend Services, Shards, or even a Monolith with a layer that provides an
aspect or two of the system’s behavior and often glues other components together.


   Middleware




    A Middleware is a layer which provides communication with instances of the system’s
components and it may also manage those instances. This way each instance is relieved of
the need to track the other instances which it accesses.
    Includes: (Message) Broker and Deployment Manager; Message Bus, Event Mediator,
Enterprise Service Bus, and Service Mesh.


   Shared Repository




    A Shared Repository stores the system’s data, maintains its integrity through
transactions, and may support subscriptions to changes in subsets of the data. That lets
other system components concentrate on implementing the business logic.
    Includes: Shared Database, Blackboard, Data Grid of Space-Based Architecture, Shared
Memory, and Shared File System.
   Proxy




   A Proxy mediates between a system and its clients, transparently taking care of some
generic functionality.
   Includes: Full Proxy and Half-Proxy; Sidecar and Ambassador; Firewall, Response
Cache, Load Balancer, Reverse Proxy and various Adapters, e.g. Anticorruption Layer,
Open Host Service, many Abstraction Layers, Repository, and even User Interface.


   Orchestrator




   An Orchestrator implements use cases as sequences of calls to the underlying
components which are usually left unaware of each other’s existence.
   Includes: Workflow Owner, Application Layer, Facade, Mediator; API Composer,
Scatter-Gather, MapReduce, Process Manager, Saga Execution Component, and Integration
(Micro-)Service.
   Sandwich




   Sandwich subdivides the largest and loosely coupled domain layer into modules or
services while the other layers remain monolithic.
   Includes: Service-Based Architecture, Space-Based Architecture, Blackboard
Architecture, Nanoservices, and Command Query Responsibility Segregation (CQRS).
   Middleware




    The line between disorder and order lies in logistics. Use a shared transport.
    Known as: (Distributed) Middleware.
    Structure: A low-level layer that provides connectivity.
    Type: Extension component.
                     Benefits                                     Drawbacks
Separates connectivity concerns from the        May become a single point of failure
services that use it
Transparent scaling of components               May increase latency
Available off the shelf                         A generic Middleware may not fit specific
                                                communication needs
    References: [EIP] has a lot of content on the implementation of messaging Middleware.
[POSA4] features a chapter on Middleware. However, those books are old. [DEDS] is about
Kafka, but it goes too far advertising it as a Shared Event Store. There is also a Wikipedia
article.

    Extracting transport into a separate layer relieves the components that implement
business logic of the need to know the addresses and statuses of each other’s instances. An
industrial-grade, third-party Middleware is likely to be more stable and provide better error
recovery than anything an average company can afford to implement on its own.
    A Middleware may function as:
    ●​ A Message Broker [POSA1, POSA4, EIP, MP] which provides a unified means of
        communication and implements some cross-cutting concerns like the persisting or
        logging of messages.
    ●​ A Deployment Manager [SAP, FSA] which collects telemetry and manages service
        instances for error recovery and dynamic scaling.
    As Middleware is ubiquitous and does not affect business logic, it is usually omitted from
structural diagrams.
   Performance
    A Middleware may negatively affect performance when compared to direct
communication between services. Old implementations (star topology) relied on a Broker
[POSA1, POSA4, EIP] that used to add an extra network hop for each message and limited
scalability. Newer Mesh-based variants avoid those drawbacks but are very complex and
may have consistency issues (according to the CAP theorem).
    A more subtle drawback is that transports which a Middleware supports or uses by
default may be suboptimal for some of the interactions in your system, causing programmers
to hack around the limitations or build higher-level protocols on top of your Middleware. Both
cases can be ameliorated by adding means for direct communication between the services
to bypass the Middleware or by using multiple specialized kinds of Middleware. However,
that adds to the complexity of the system – the very issue the Middleware promised to help
with.


   Dependencies
   Each service depends both on the Middleware and on the API of every service it
communicates with.




  You may decide to use an Anticorruption Layer over your Middleware just in case you
may need to change its vendor in the future. That will trade performance for flexibility.


   Applicability
   Middleware helps:
   ●​ Multi-component systems. When a service has several instances deployed which
      need to be accessed, its clients must know the addresses of (or have channels to) its
      instances and use an algorithm for instance selection. As the number of services
      grows, so does the amount of information about the instances of other services that
      each service needs to track. Even worse, services sometimes crash or are being
      redeployed, requiring complicated algorithms that queue messages to deliver them in
      order once the recipient service returns to life. It makes all the sense in the world to
      use a dedicated component to take care of all of that.
   ●​ Dynamic scaling. It is good to have a single, even if virtual, component that manages
      routes for interservice messaging to account for newly deployed (or destroyed)
      service instances.
   ●​ Blue-green deployment, canary release, or dark launching (traffic mirroring). It is
      easier to switch, whether fully or in part, to a new version of a service when the
      communication is centralized.
   ●​ System stability. Most implementations of Middleware guarantee message delivery
      with unstable networks and failing components. Many persist messages to be able to
      recover from failures of the Middleware itself.

   Middleware hurts:
   ●​ Critical real-time paths. An extra layer of message processing is bad for latency.
      Such messages may need to bypass the Middleware, likely via pre-established
      message channels.


   Relations




   Middleware:
   ●​ Extends Services, Service-Oriented Architecture or, in rare cases, Shards or Layers.
   ●​ Can participate in a Bus of Buses (Hierarchy) or be merged with other extension
      metapatterns.
   ●​ Is closely related to Shared Repository. A persistent Middleware employs a Shared
      Repository.
   ●​ Is usually implemented by a Mesh or Microkernel (which is often based on a Mesh).


   Variants by functionality
   There are several dimensions of freedom with a Middleware, some of them may be
configurable:


   By addressing (channels, actors, pub/sub, gossip)
   Systems vary in the way their components address each other:
   ●​ Channels (one to one) – components which need to communicate establish a
      message channel between them. Once created, the channel accepts messages or a
      data stream on its input end and transparently delivers them to its output end.
      Examples: sockets, Unix pipes, and private chats.
   ●​ Actors (many to one) – each component has a public mailbox. Any other component
      that knows its address or name may push a message into it. Examples: e-mail.
   ●​ Publish/subscribe (one to many) – a component can publish events to topics. Other
      components subscribe to those topics and one or all of the subscribers receive
      copies of a published event. Examples: IP multicast and subscriptions for e-mail
      notifications.
   ●​ Gossip (many to many) – an instance of a component periodically synchronizes its
      version of the system's state with random other instances, which further spread the
      updates. As time passes, more and more participants become aware of the changes
      in the system, leading to eventual consistency of the replicas of the system's state.


   By flow (notifications, request/confirm, RPC)
   Control flow may take one or more of the following approaches:
   ●​ Notifications – a component sends a message about an event that occurred and
      does not really care about the further consequences or wait for a response.
   ●​ Request/confirm – a component sends a message which requests that another
      component does something and sends back the result. The sender may execute
      other tasks meanwhile. A request usually includes a unique id that will be added to
      the confirmation for the Middleware to know which of the requests in progress the
      confirmation belongs to.
   ●​ Remote procedure call (RPC) is usually built on top of a request/confirm protocol.
      The difference is that the sender blocks on the Middleware while waiting for the
      confirmation, thus to the application code the whole process of sending the request
      and waiting for the confirmation looks like a single method call.


   By delivery guarantee
  If the transport (network) or the destination fails, a message may not be processed, or
may be processed twice because of retries. A Middleware may promise to deliver messages:
  ●​ Exactly once. This is the slowest case which is implemented through distributed
       transactions. If the network, Middleware itself, or the message handler fails, there is
       no side effect, and the whole process of delivering and executing the message is
       repeated. The exactly once contract is used for financial systems and accounting
       where money should never disappear or duplicate during a transfer.
  ●​ At least once. On failure the message is redelivered, but the previous message could
       have already been processed (if only the confirmation was lost), thus there is a
       chance for a message to be processed twice. If the message is idempotent [MP],
       meaning that it sets a value (x = 42) instead of incrementing or decrementing it (x = x
       + 2), then we can more or less safely process it multiple times (x = 42; x = 42; x =
       42;) and use the relatively fast at least once guarantee.
  ●​ At most once. If anything fails, the message is lost and never retried. This is the
       fastest of the three guarantees, suitable for such monitoring applications as weather
       sensors – it is not too bad if a single temperature measurement disappears when you
       receive hundreds of them every day.
  ●​ At will (no guarantee). As with the bare UDP transport, a message may disappear,
       become duplicated, or arrive out of order. That fits real-time streaming protocols
       (video or audio calls) where it is acceptable to skip a frame while a frame coming too
       late is of no use at all. Each frame contains its sequence number, and it is up to the
       application to reorder and deduplicate the frames it receives.
   By persistence
    A Middleware with a delivery guarantee needs to store messages whose delivery has not
yet been confirmed. They may be:
    ●​ Written to a data store of the broker.
    ●​ Persisted in a distributed data store in brokerless (Mesh) systems.
    ●​ Replicated over an in-memory Mesh storage (like Data Grid).

    If the messages are stored indefinitely, the Middleware becomes a Persistent Event Log
or even a Shared Event Store with the schemas of the stored events coupling the involved
services [DEDS] just like the database schema does in Shared Repository.


   By structure (Microkernel, Mesh, Broker)




    A Middleware may be:
    ●​ Implemented by an underlying operating or virtualization system (see Microkernel).
    ●​ Run as a Mesh of identical modules co-deployed with the distributed components in
       their Sidecars.
    ●​ Rely on a single broker [POSA1, POSA4, EIP] for coordination.
    The last configuration is simpler but features a single point of failure unless multiple
instances of the broker are deployed and kept synchronized.


   Examples
   There are several patterns which extend Middleware with other functions:
   ●​ A Persistent Event Log allows for replaying past events.
   ●​ A Service Mesh adds a Sidecar with shared libraries to every service instance it
      hosts.
   ●​ A Message Bus uses Adapters to support a variety of protocols.
   ●​ An Event Mediator orchestrates request processing for the services it connects.
   ●​ An Enterprise Service Bus both supports multiple protocols and orchestrates request
      processing.
   Persistent Event Log, Shared Event Store




    When a Middleware persists messages, it takes on the function (and drawbacks) of a
Shared Repository. A Persistent Event Log allows to replay events incoming to a given
service (to help a debug session or fix data corrupted by a bug) while a Shared Event Store
also captures changes of the internal states of the services [DEDS], thus replacing their
private databases. However, with either approach, changing an event field impacts all the
services that use the event and may involve rewriting the entire event log (the system’s
history) [DEDS].


   Service Mesh




    Service Mesh [FSA, MP] is a smart Mesh-based Middleware that manages service
instances and employs at least one co-located Proxy (called Sidecar) per service instance
deployed. The Sidecars may provide protocol translation and cover cross-cutting concerns
such as encryption or logging. They make a good place for shared libraries.
    The internals of Service Mesh are discussed in the Mesh chapter.
   Message Bus




    A Message Bus [EIP] employs one or more Adapters per service to let the services
intercommunicate even if they differ in protocols. That helps to integrate legacy services
without major changes to their code but it degrades the overall performance as up to two
protocol translations per message are involved.


   Event Mediator




   Event Mediator [FSA], which pervades both Event-Driven Architectures and
Nanoservices, combines a Middleware (used for the delivery of messages) and an
Orchestrator (that coordinates high-level use cases). A message arrives to a service and is
responded to without any explicit support on the service’s side – it appears out of thin
Middleware which implements the entire integration logic.
   Slightly more details on the Event Mediator are provided in the Orchestrator chapter.
   Enterprise Service Bus (ESB)




   Enterprise Service Bus (ESB) [FSA] is a mixture of Message Bus and Event Mediator. A
ESB blends a Middleware and an Orchestrator and adds an Adapter per service as a
topping. It emerged to connect components that originated in incompatible networks of
organizations that had been acquired by a corporation.
   See the chapter about Service-Oriented Architecture.


   Evolutions
   A Middleware is unlikely to be removed (though it may be replaced) once it is built into a
system. There are few evolutions for Middleware because it is usually a third-party product
and thus unlikely to be modified in-house:
   ●​ If the Middleware in use does not fit the preferred mode of communication between
       some of your services, there is the option to deploy a second, specialized
       Middleware.
   ●​ If several existing systems need to be merged, that is accomplished by adding yet
      another layer of Middleware, resulting in a Bottom-up Hierarchy (Bus of Buses).




   Summary
   A Middleware is a ready-to-use component that provides a system of services with
means of communication, scalability, and error recovery. It is very common in distributed
backends.
   Shared Repository




   Knowledge itself is power. Sharing data is simple (& stupid).
   Known as: Shared Repository [POSA4].
   Structure: A layer of data shared among higher-level components.
   Type: Extension for Services or Shards.
                    Benefits                                     Drawbacks
Supports domains with coupled data            A single point of failure
Implements data access and synchronization All the services depend on the schema of the
(consistency) concerns                        shared data
Helps saving on hardware, licenses, traffic, A single data store technology may not fit the
and administration                            needs of all the services equally well
Quick start for a project                     Limits scalability
   References: [DDIA] is all about databases; [FSA] has chapters on Service-Based
Architecture and Space-Based Architecture; [DEDS] deals with Shared Event Store.

     A Shared Repository builds communication in the system around its data, which is
natural for data-centric domains and multiple instances of stateless services and may often
simplify the development of a system of Services which need to exchange data. It covers the
following concerns:
     ●​ Storage of the entire domain data.
     ●​ Keeping the data self-consistent by providing atomic transactions for use by the
        application code.
     ●​ Communication between the services (if the repository supports notifications on data
        change).
     ●​ Data aggregation and analytics (if the database engine supports complex queries).
     The drawbacks are extensive coupling (it’s hard to alter a thing which is used in many
places throughout the entire system) and limited scalability (even distributed databases
struggle against distributed locks and the need to keep their nodes’ data in sync).
   Performance
     A shared database with consistency guarantees (ACID) is likely to lower the total
resource consumption compared to one database per service (as the services don’t need to
implement and keep updated CQRS views of other services’ data) but it increases latency
and it may become the system’s performance bottleneck. Moreover, by using a shared
database services lose the ability to choose the database technologies which best fit their
tasks and data.
     Another danger lies with locking records inside the database. Different services may use
different order of tables in transactions, hitting deadlocks in the database engine which show
up as transaction timeouts.
     Non-transactional distributed data stores may be very fast when colocated with the
services (see Space-Based Architecture) but the resource consumption becomes very high
because of the associated data duplication (as every instance of each service gets a copy of
the entire dataset) and simultaneous writes may corrupt the data (cause inconsistencies or
merge conflicts).


   Dependencies
    Normally, every service depends on the repository. If the repository does not provide
notifications on changes to the data, the services may need to communicate directly, in
which case they will also depend on each other through choreography or mutual
orchestration.
    Any dependencies on the repository technology and the data schema are dangerous for
long-running projects as both of them may need to change sooner or later. Decoupling the
code from the data storage is done with yet another layer of indirection which is called a
Database Abstraction Layer (DAL), a Database Access Layer [POSA4], or a Data Mapper
[PEAA]. The DAL, which translates between the data schema and database’s API on one
side and the business logic’s SPI on the other side, may reside inside each service or wrap
the database:




    Still, the DAL does not remove shared dependencies and only adds some flexibility. It
seems that there is a peculiar kind of coupling through shared components: if one of the
services needs to change the database schema or technology to better suit its needs, it is
unable to do so because other components rely on (and exploit) the old schema and
technology. Even deploying a second database, private to the service, is often not an option,
as there is no convenient way to keep the databases in sync.


   Applicability
   Shared Repository is good for:
   ●​ Data-centric domains. If most of your domain’s data is used in every subdomain,
      keeping any part of it private to a single service will be a pain in the system design.
      Examples include a ticket reservation system and even the minesweeper game.
   ●​ A scalable service. When you run several instances of a service, like in
      Microservices, the instances are likely to be identical and stateless, with the service’s
      data pushed out to a database shared among the instances.
   ●​ Huge datasets. Sometimes you may need to deal with a lot of data. It is unwise
      (meaning expensive) to stream and replicate it between your services just for the
      sake of ensuring their isolation. Share it instead. If the data does not fit in an ordinary
      database, some kind of Space-Based Architecture (which was invented to this end)
      may become your friend.
   ●​ Quick simple projects. Don’t over-engineer if the project won’t live long enough to
      benefit from its flexibility. You may also save a buck or two on the storage.

   Shared Repository is bad for:
   ●​ Quickly evolving, complex projects. As everything changes, you just cannot devise a
      stable schema, while every change of the database schema breaks all the services.
   ●​ Varied forces and algorithms. Different services may require different kinds of data
      stores to work efficiently.
   ●​ Big data with random writes. Your data does not fit on a single server. If you want to
      avoid write conflicts, you must keep all the database nodes synchronized, which kills
      performance. If you let them all broadcast their changes asynchronously, you get
      collisions. You may want to first decouple and shard the data as much as possible,
      and then turn your attention to esoteric data stores, specialized caches, and even
      tailor-made Middleware to get out of the trouble.


   Relations




   Shared Repository:
   ●​ Extends Services, Service-Oriented Architecture, Shards, or occasionally Layers.
   ●​ Is a part of a Sandwich, persistent Middleware, or Nanoservices.
   ●​ Is closely related to Middleware.
   ●​ May be implemented by a Mesh.


   Examples
    Shared Repository is a sibling of Middleware. While a Middleware assists direct
communication between services (shared-nothing messaging), a Shared Repository grants
them indirect communication through access to an external state (similar to shared memory)
which usually stores all the data for the domain.
    A Shared Repository may provide a generic interface (e.g. SQL) or a custom API (with a
domain-aware Adapter / ORM for the database). The repository itself can be anything
ranging from a trivial OS file system or a memory block accessible from all the components
to an ordinary database to a Mesh-based, distributed tuple space:
    ●​ A Shared Database, Shared File System, and Shared Memory are just what you
        think they are.
   ●​ A Blackboard provides a shared solution space for several algorithms to cooperate
      on a task.
   ●​ A Data Grid is a distributed in-memory data store that replicates data among many
      instances of multiple services.
   ●​ A Persistent Event Log stores every message sent between services for a possible
      future use.
   ●​ Stamp Coupling is an approach for collecting data spread over the components of a
      Pipeline.


  Shared Database, Integration Database, Data Domain, Database of
Service-Based Architecture




    Shared Database [EIP], Integration Database, or Data Domain [SAHP] is a single
database available to several services. The services may subscribe to data change triggers
in the database itself or notify each other directly about domain events. The latter is often the
case with Service-Based Architecture which consists of large services dedicated to
subdomains.
   Shared File System




    As a file system is a kind of shared dictionary, writing and reading files can be used to
transfer data between applications. A data processing Pipeline which stores intermediate
results in files benefits from the ability to restart its calculation from the last successful step
because files are persistent [DDIA].
   Shared Memory




    Several actors (processes, modules, device drivers) communicate through one or more
mutually accessible data structures (arrays, trees, or dictionaries). Accessing a shared
object may require some kind of synchronization (e.g. taking a mutex) or employ atomic
variables. Notwithstanding that communication via shared memory is the archenemy of
(shared-nothing) messaging it is actually used to implement messaging: high-load
multi-process systems (web browsers and high-frequency trading) rely on shared memory
mailboxes for messaging between their constituent processes.


   Blackboard




    Blackboard [POSA1, POSA4] was used for non-deterministic calculations where several
algorithms were concurring and collaborating to gradually build a solution from incomplete
inputs. The control (Orchestrator) component schedules the work of several knowledge
sources (Services) which encapsulate algorithms for processing the data stored in the
blackboard (Shared Repository) named after the well-known collaborative tool used for a
brainstorming session. This approach has mostly been superseded by convolutional neural
networks.
    Examples: several use cases are mentioned on Wikipedia.
   Data Grid of Space-Based Architecture (SBA), Replicated Cache,
Distributed Cache




    The Space-Based Architecture (SBA) [SAP, FSA] is a Service Mesh (a Mesh-based
Middleware with at least one Proxy per service instance) which also implements an
in-memory tuple space (shared dictionary). Although it does not provide a full-featured
database interface it has very good performance, elasticity, and fault tolerance, while some
implementations allow for dealing with datasets which are much larger than anything
digestible by ordinary databases. Its drawbacks include write collisions and high operating
costs (huge traffic for data replication and lots of RAM to store the replicas).
    The main components of the architecture are:
    ●​ Processing Units – the Services with the business logic. There may be one class of
        Processing Units, making SBA look like Replicated Load-Balanced Services, or
        multiple classes, in which case the architecture becomes similar to Microservices
        with a Shared Database.
    ●​ Data Grid (Replicated Cache [SAHP]) – a Mesh-based in-memory data store. Each
        node of the Data Grid is co-located with a single instance of a Processing Unit,
        providing the latter with very fast access to the data. Changes to the data are
        replicated across the grid by its virtual Data Replication Engine which is usually
        implemented by every node of the grid.
    ●​ Persistent Database – an external database which the Data Grid replicates (caches).
        Its schema is encapsulated in the Readers and Writers.
    ●​ Data Readers – components that read any data not found in the Data Grid from the
        Persistent Database. Most setups employ Readers upon starting the system to
        upload the entire contents of the database into the memory of the nodes.
    ●​ Data Writers – components that replicate the changes done in the Data Grid to the
        persistent storage to assure that no updates are lost if the system is shut down.
        There can be a pair of Reader and Writer per class of Processing Units (subdomain)
        or a global pair that processes all read and write requests.
    SBA provides nearly perfect scalability (high read and write throughput as all the data is
cached) and elasticity (new instances of Processing Units are created and initialized very
quickly as they copy their data from already running units with no need to access the
Persistent Database). Though for smaller datasets the entire database is replicated to every
node of the grid (the Replicated Cache mode), Space-Based Architecture also allows for
processing datasets that don’t fit into the memory of a single node by assigning each node a
shard of the dataset (the Distributed Cache mode).
    The drawbacks of this architecture include:
    ●​ Structural and operational complexity.
    ●​ Very basic dictionary-like interface of the tuple space (no joins or other complex
       operations).
    ●​ High traffic for data replication among the nodes.
    ●​ Data collisions if multiple clients change the same piece of data simultaneously.


   Persistent Event Log, Shared Event Store




     A data store for events (an event log for interservice events or an event store for internal
state changes) can be used as a Middleware: an event producer writes its events to a topic
in the repository while the event consumers get notified as soon as a new record appears.


   (inexact) Stamp Coupling




   Stamp Coupling [SAHP] happens when a single data structure passes through an entire
Pipeline, with separate fields of the data structure matching individual processing steps.
   A choreographed system with no shared databases does not provide any way to
aggregate the data spread over its multiple services. If we need to collect everything known
about a user or purchase, we pass a query message through the system, and every service
appends to it whatever it knows of the subject, just as administrative offices used to rubber
stamp the paper documents which passed through them. The unified message becomes a
kind of virtual (temporary) Shared Repository which the services (Content Enrichers
according to [EIP]) write to. This also manifests in the dependencies: all the services depend
on the format of the query message as they would on the schema of a Shared Repository,
instead of depending on one of their neighbors, as is usual with Pipelines.


   Evolutions
   Once a database appears, it is unlikely to go away. I see the following evolutions to
improve performance of the data layer:
   ●​ Shard the database.




   ●​ Use Space-Based Architecture for dynamic scalability.




   ●​ Divide the data into private databases.
   ●​ Deploy specialized data stores (Polyglot Persistence).




   Summary
    A Shared Repository encapsulates a system’s data, allowing for data-centric
development and kickstarting Service-Based architectures through simplifying interservice
interactions. Its downsides are a frozen data schema and limited performance.
   Proxy




   Should I build the wall? A layer of indirection between your system and its clients.
   Known as: Proxy [GoF].
   Structure: A layer that pre-processes and/or routes user requests.
   Type: Extension component.
                   Benefits                                         Drawbacks
Separates cross-cutting concerns from the        A single point of failure
services
Decouples the system from its clients            Most proxies degrade latency
Low attack surface
Several kinds of Proxies are available off the
shelf
   References: Half of [DDS] is about the use of Proxies. See also: [POSA4] on Proxy;
Chris Richardson and Microsoft on API Gateway; Martin Fowler on Gateway, Facade, and
API Gateway.

   A Proxy stands between a (sub)system’s implementation and its users. It receives a
request from a client, does some pre-processing, then forwards the request to a lower-level
component. In other words, a Proxy encapsulates selected aspects of the system’s
communication with its clients by serving as yet another layer of indirection. It may also
decouple the system’s internals from changes in the public protocol. The main functions of a
Proxy include:
   ●​ Isolation – the Proxy hides the internals of the system behind it from the clients. This
       both improves security because access to other system components is supervised
       and permits changes to the system’s components or structure as nothing external
       knows what’s behind the Proxy.
   ●​ Translation – the Proxy may convert between the system’s internal protocol and its
       published interfaces. User Interface is a translating Proxy taken to extremes: it
      represents the system’s internal data and commands as human-readable
      information.
   ●​ Routing – the Proxy tracks addresses of deployed instances of the system’s
      components and is able to forward a client’s request to the shard or service which
      can handle it. Clients need to know only the public address of the Proxy. A Proxy
      may also respond on its own if the request is invalid or there is a matching response
      in the Proxy’s cache.
   ●​ Offloading – a Proxy may implement generic aspects (cross-cutting concerns) of the
      system’s public interface, such as authentication, authorisation, encryption, or
      request logging which would otherwise need to be implemented by the underlying
      system components. That allows for the services to concentrate on what you write
      them for – the business logic.


   Performance
   Most kinds of proxies trade latency (the extra network hop) for some other quality:
   ●​ A Firewall slows down processing of good requests but protects the system from
      attacks.
   ●​ Both a Load Balancer and a Dispatcher allow for the use of multiple servers (with
      identical or specialized components, respectively) to improve the system’s throughput
      but they still increase its minimal latency.
   ●​ An Adapter adds compatibility but its latency cost is higher than with other Proxies as
      it not only forwards the original message but also changes its payload – an activity
      which involves data processing and serialization.

   A Cache is a bit weird in that respect. It improves latency and throughput for repeated
requests but degrades latency for unique ones. Furthermore, it is often colocated with some
other kind of Proxy to avoid the extra network hop between the Proxies, which makes
caching almost free in terms of latency.


   Dependencies
    Proxies widely vary in their functionality and level of intrusiveness. The most generic
proxies, like Firewalls, may not know anything about the system or its clients. A Response
Cache or Adapter must parse incoming messages, thus it depends on the communication
protocol and message format. A Load Balancer or Dispatcher is aware of both the protocol
and system composition.
    In fact, because Proxies tend to be configurable (on startup or through their APIs), there
is no need to modify the code of a Proxy each time something changes in the underlying
system.


   Applicability
   Proxy helps with:
   ●​ Multi-component systems. Having multiple types and/or instances of services means
      that a client needs to know the components’ addresses to access them. A Proxy
      encapsulates that knowledge and may also provide other common functionality as an
      extra benefit.
   ●​ Dynamic scaling or sharding. The Proxy both knows the system’s structure (the
      address of each instance of a service) and delivers user requests, thus it is the place
      to implement sharding (when a service instance is dedicated to a subset of users) or
      load balancing (when any service instance can serve any user) and even manage
      the size of the Pool of service instances.
   ●​ Multiple client protocols. When the Proxy is the endpoint for the system’s users it may
      translate multiple external (user-facing) protocols into a unified internal
      representation. See also Backends for Frontends.
   ●​ System security. Though a Proxy does not make a system more secure, it takes
      away the burden of security considerations from the services which implement the
      business logic, improving the separation of concerns and making the system
      components more simple and stupid. An off-the-shelf Proxy may be less vulnerable
      compared to in-house services (but don’t disregard security through obscurity!).

   Proxy hurts:
   ●​ Critical real-time paths. It adds an extra hop in request processing, increasing latency
      for thoroughly optimized use cases. Such requests may need to bypass Proxies.


   Relations




   Proxy:
   ●​ Extends Monolith or Layers (forming Layers), Shards, or Services.
   ●​ Can be extended with another Proxy or merged with an Orchestrator into an API
      Gateway.
   ●​ Can be a part of a Sandwich.
   ●​ At least one Proxy per service is employed by Message Bus, Enterprise Service Bus,
      Service Mesh, and Hexagonal Architecture.
   ●​ Is a special case (when there is a single kind of client) of Backends for Frontends.


   Variants by transparency
   A Proxy may either fully isolate the system which it represents or merely help establish
connections between clients and servers. This resembles closed and open layers because a
Proxy is a layer between a system and its clients.
   Full Proxy




    A Full Proxy processes every message between the system and its clients. It completely
isolates the system and may meddle with the protocols but it is resource-heavy and adds to
latency. Adapters and Response Caches are always Full Proxies.


   Half-Proxy




    A Half-Proxy intercepts, analyzes, and routes the session establishment request from a
client but then goes out of the loop. It may still forward the subsequent messages without
looking into their content or it may even help connect the client and server directly, which is
known as direct server return (DSR). This approach is faster and much less resource-hungry
but is also less secure and less flexible than that of Full Proxy. A Firewall, Load Balancer, or
Reverse Proxy may act as a Half-Proxy. IP telephony servers often use DSR: the server
helps call parties find each other and then establish direct media communication.
   Variants by placement
    As a Proxy stands between a (sub)system and its client(s), we can imagine a few ways
to deploy it and then generalize our observation to other kinds of system components:


   Separate deployment: Standalone




    We can deploy a Proxy as a separate system component. This has the downside of an
extra network hop (higher latency) in the way of every client request to the system and back
but that is unavoidable in the following cases:
    ●​ The Proxy uses a lot of system resources, thus it cannot be colocated with another
        component. This mostly affects Firewall and Cache.
    ●​ The Proxy is stateful and deals with multiple services, which is true for a Load
        Balancer, Reverse Proxy, or API Gateway.


   On the system side: Sidecar




    We can often co-locate a Proxy with our system when the latter is not distributed. That
avoids the extra network delay, traffic, and operational complexity and does not add any new
hardware which can fail at the most untimely moments. Such a placement is called Sidecar
[DDS] (after the motorcycle add-on) and it is mostly applicable to Adapters.
    It should be noted that Sidecar – co-locating a generic component and business logic –
is more of a DevOps approach than an architectural pattern, thus we can see it used in a
variety of ways [DDS]:
    ●​ As a Proxy between a component and its clients.
   ●​ As an extra service that provides observability or configures the main service.
   ●​ As a layer containing general-purpose utilities.
   ●​ As an Adapter for Middleware.




    Service Mesh (the Middleware for Microservices) makes heavy use of Sidecars for
co-locating any kind of generic code with every instance of a Microservice.


   On the client side: Ambassador




   Finally, a Proxy may be co-located with a component’s clients, making it an Ambassador
[DDS], which is good for:
   ●​ Low-latency systems with stateful shards – each client should access the shard that
       has their data, which only the Proxy knows how to choose.
   ●​ Adapters that help client applications use an optimized or secure protocol.

    Notably, a Plugin may act as an Ambassador for its origin subsystem. It makes local
decisions in some scenarios while others cause it to communicate with the service it
represents. See Ambassador Plugin.
    Examples
    Proxies are ubiquitous in backend systems as using one or several of them frees the
underlying code from the need to provide boilerplate non-business-logic functionality. It is
common to have several kinds of Proxies deployed sequentially (e.g. API Gateways behind
Load Balancers behind a Firewall) with many of them pooled to improve performance and
stability. It is also possible to employ multiple kinds of Proxies, each serving its own kind of
client, in parallel, resulting in Backends for Frontends.

    As Proxies are used for many purposes, there are a variety of their specializations and
names. Below is a very rough categorization, complicated by the fact that real-world Proxies
often implement several categories at once:

For example, NGINX claims to be: an HTTP web server, Reverse Proxy, content Cache, Load Balancer, TCP/UDP
Proxy server, and mail Proxy server – all at once.

    ●​ A Firewall defends a system from attacks.
    ●​ A Response Cache reuses a system’s responses to reduce load on the system.
    ●​ A Load Balancer evenly distributes requests over several instances of a service.
    ●​ A Reverse Proxy dispatches requests that come through a single entry point to
       several internal services.
    ●​ An Adapter translates between a pair of protocols or interfaces.
    ●​ An API Gateway parses a client protocol, interprets compound requests, and
       forwards the subrequests to multiple internal services.
    ●​ A User Interface represents a system in a way convenient for human interaction.


    Firewall, (API) Rate Limiter, API Throttling




    The Firewall is a component for white- and black-listing network traffic, mostly to protect
against attacks. It is possible to use both generic hardware Firewalls on the external
perimeter for brute force (D)DoS protection and more complex access rules at a second
layer of software Firewalls to protect critical data and services from unauthorized access.
     Rate Limiting makes sure that no single client uses too much of the system’s resources –
it sets a limit on how many requests from a single source the system can process over a unit
of time. Any requests over the limit are rejected.
     Throttling differs from Rate Limiting in that over-the-limit requests are queued for later
processing, effectively slowing down communication by overly active clients.


  Response Cache, Read-Through Cache, Write-Through Cache,
Write-Behind Cache, Cache, Caching Layer, Distributed Cache,
Replicated Cache




    If a system often receives identical requests, it is possible to remember its responses to
most frequent of them and return the cached response without fully re-processing the
request. The real thing is more complicated because users tend to change the data which
the system stores, necessitating a variety of cache refresh policies. A Response Cache may
be co-located with a Load Balancer or it may be [DDS] sharded (each Cache processes a
unique subset of requests) and/or replicated (all the Caches are similar) and thus require a
Load Balancer of its own.
    This kind of component is called Response Cache because it stores the system’s
responses to requests of its users or just Cache [DDS] because it is the most common kind
of a Cache in systems architecture.
    If the cached subsystem is a database, we can discern between read and write requests:
    ●​ Read-Through Cache is when the Cache is updated on a miss for a read request but
         is transparent to or invalidated by write requests.
    ●​ Write-Through Cache is when the Cache is updated by write requests that pass
         through it.
    ●​ Write-Behind is when the Cache aggregates multiple write requests to later send
         them to the database as a batch, saving bandwidth and possibly merging multiple
         updates of the same key.

   It is possible to combine multiple servers into a virtual Caching Layer [DDS]:
   ●​ In the simplest case, which does not require any additional instrumentation aside
        from a Load Balancer, the instances of the Caches are independent and may return
        stale results.
   ●​ In a Distributed Cache, driven by a Sharding Proxy, every server (shard) holds a
      subset of the cached data, thus allowing for caching datasets which don’t fit in a
      single computer’s memory.
   ●​ In a Replicated Cache the datasets of all the servers are identical and synchronized
      on any modification. This scales the cache’s throughput but requires a kind of
      synchronization engine, e.g. a Data Grid.


  Load Balancer, Sharding Proxy, Cell Router, Messaging Grid,
Scheduler




    Here we have a hardware or software component which distributes user traffic among
multiple instances of a service:
    ●​ A Sharding Proxy [DDS] selects a shard based on specific data which is present in a
        request (OSI level 7 request routing) for a system where each shard owns a part of
        the system’s state, therefore only one (or a few for replicated shards) of the shards
        has the data required to process the client’s request.
    ●​ A Load Balancer [DDS] for a Pool of stateless instances or Replicas, or a Messaging
        Grid [FSA] of Space-Based Architecture evenly distributes the incoming traffic over
        identical request processors (OSI level 4 load balancing) to protect any instance of
        the underlying system from overload. In some cases it needs to be session-aware
        (process OSI level 7) to assure that all the requests from a client are forwarded to the
        same instance of the service [DDS].
    ●​ It may forward read requests to Read-Only Replicas of the data while write requests
        are sent to the leader database (CQRS-like behavior).
    ●​ A Cell Router chooses a data center which is the closest to the user’s location.
    Load Balancers are very common in high-load backends. High-availability systems
deploy multiple instances of a Load Balancer in parallel to remain functional if one of the
Load Balancers fails. CPU-intensive applications (e.g. 3D games) often post asynchronous
tasks for execution by Thread Pools under the supervision of a Scheduler. A similar pattern
is found in OS kernels and fiber or actor frameworks where a limited set of CPU-affined
threads is scheduled to run a much larger number of tasks.
  Dispatcher, Reverse Proxy, Ingress Controller, Edge Service,
Microgateway




    A Reverse Proxy, Ingress Controller, Edge Service, or Microgateway is a router that
stands between the Internet and the organization’s internal network. It allows clients to use a
public address for the system without knowing how and where their requests are processed.
It parses user requests and forwards them to an internal server based on the requests’
bodies. A Reverse Proxy can be extended with a firewall, SSL termination, load balancing,
and caching functionality. Examples include Nginx.
    Dispatcher [POSA1] is a similar component for a single-process application. It serves a
complex command line interface by receiving and preprocessing user commands only to
forward each command to a module which knows how to handle it. The modules may
register their commands with the Dispatcher at startup or there may be a static dispatch
table in the code.
    You could have noticed that Dispatcher or Reverse Proxy is quite similar to Load
Balancer or Sharding Proxy – they differ mostly in what kind of system lies below them:
Services or Shards.
  Adapter, Anticorruption Layer, Abstraction Layer, Open Host Service,
Gateway, Message Translator, API Service, Cell Gateway, (inexact)
Backend for Frontend, Database Access Layer, Data Mapper,
Repository, Driver




     An Adapter [GoF, DDS] is a mostly stateless Proxy that translates between an internal
and public protocol and API formats. It may often be co-located with a Reverse Proxy. When
it adapts messages, it is called a Message Translator [EIP, POSA4].
     Adapters are often found between two system components (in Hexagonal Architecture)
or between a component and Middleware (in Enterprise Service Bus and Service Mesh).
     In [DDD], when one component (consumer) depends on another (supplier), there may be
an Adapter in between to decouple them. It is called Anticorruption Layer [DDD] (as it
protects its host from changes in its dependencies) when owned by the consumer’s team or
Open Host Service [DDD] (for its readiness to serve any clients) if the supplier adds it to
grant one or more stable interfaces (Published Languages [DDD]).
     A Gateway [PEAA] or an API Service often implies an Adapter with extra functionality,
like Reverse Proxy, authorization, and authentication. Cell Gateway is a Gateway for a Cell.
     When a Gateway translates a single public API method into several calls towards internal
services, it becomes an API Gateway [MP] which is an aggregate of Proxy (protocol
translation) and Orchestrator (integration of the lower-level services).
     An Adapter between an end-user client (web interface, mobile application, etc.) and the
system’s API is often called Backend for Frontend. It decouples the UI from the
backend-owned system’s API, giving the teams behind both components the freedom to
work more independently as changes in one component no longer directly affect the other.
     Adapters between software and hardware components are called (device) Drivers.
     There is also a whole bunch of Abstraction Layers that aim to protect the business logic
from its environment, the idea which is perfected by Hexagonal Architecture:
     ●​ Hardware Abstraction Layer (HAL) hides details of hardware to make the code which
         controls it portable.
     ●​ Operating System Abstraction Layer (OSAL) or Platform Abstraction Layer (PAL)
         abstracts the OS to make the application cross-platform.
    ●​ Database Abstraction Layer (DBAL or DAL), Database Access Layer [POSA4] or
       Data Mapper [PEAA] attempts to help building database-agnostic applications by
       making all the databases look the same.
    ●​ Repository [PEAA, DDD] provides methods to access a record stored in a database
       as if it were an object in the application’s memory.

An Adapter creates a layer of indirection between your code and a library or service which it uses. If the external
component’s interface changes, or you need to substitute a component with an incompatible implementation from
another vendor, and your code accesses the component directly, you will have to make many changes throughout
your code. However, if there is an Adapter in-between, your code depends only on the interface of the Adapter.
And when the external component changes or is replaced, only the relatively small Adapter’s implementation
needs to change while your main code is blessed with ignorance of what lies beyond the Adapter’s borders.

    API Gateway




    API Gateway [MP] is a fusion of Gateway (Proxy) and API Composer (Orchestrator). The
Gateway aspect encapsulates the external (public) protocol while the API Composer
translates the system’s high-level public API methods into multiple (usually parallel) calls to
the APIs of internal components, collects the results, and conjoins them into a response.
    API Gateway is discussed in more detail under Orchestrator.
   User Interface, Presentation Layer, Separated Presentation,
Command Line Interface (CLI), Graphical User Interface (GUI),
Frontend, Human-Machine Interface (HMI), Man-Machine Interface
(MMI), Operator Interface




    An Adapter between a human and a computer system is called a User Interface (UI) or
Presentation Layer [DDD]. Though a UI mainly translates user actions into commands to the
underlying system and presents the results which the system returns and other information
supposedly important to the user, it may also include integration logic (use cases) which are
occasionally tightly coupled to the visual behavior. UI comes in several flavors:
    ●​ Command Line Interface (CLI) is text-based and sequential – it executes one
       command at a time. It’s the simplest kind of UI.
    ●​ Graphical User Interface (GUI) is built around graphical representation of information
       and controls. It may rely on the windowing system of the underlying OS, a third-party
       framework, or build something unique, which takes place in games.
    ●​ Frontend is an Ambassador executed by a client’s browser on the system’s behalf.
    ●​ Human-Machine Interface (HMI) or Man-Machine Interface (MMI) is usually used for
       human interaction with an embedded system. Sometimes this term may include both
       input / output hardware (e.g. mouse and display, or touch screen) and software that
       operates it.
    ●​ Operator Interface is an HMI that grants its user access to a system of several
       embedded devices.
    Separated Presentation is, basically, another name for User Interface except that this
pattern focuses on dispensability of any implementation of a UI: the same system can be
driven by a CLI, GUI, or Frontend without noticing any difference. Many variants of
Separated Presentation are known as MVP and MVC families of patterns discussed under
Hexagonal Architecture.


   Evolutions
   It usually makes little sense to get rid of a Proxy once it has been integrated into a
system. The only real drawback to using a Proxy is a slight increase in latency for user
requests which may be mitigated through the creation of bypass channels between the
clients and a service which needs low latency. The other drawback of the pattern, the Proxy
being a single point of failure, is countered by deploying multiple instances of the Proxy.
    As Proxies are usually third-party products, there is not much that we can change about
them:
    ●​ We can add another kind of a Proxy on top of an existing one.




   ●​ We can use a stack of Proxies per client, making Backends for Frontends.




   Summary
     A Proxy represents your system to its clients and takes care of some aspects of the
communication. It is common to see multiple Proxies deployed sequentially as they are often
stackable.
   Orchestrator




    One ring to rule them all. Make a component to integrate other components.
    Known as: Orchestrator [MP, FSA], Orchestrated Services, Service Layer [PEAA],
Application Layer [DDD], Wrapper Facade [POSA4], Multi-Worker [DDS], Control, Workflow
Owner [FSA] of Microservices, and Processing Grid [FSA] of Space-Based Architecture.
    Structure: A layer of high-level business logic built on top of lower-level services.
    Type: Extension component.
                    Benefits                                        Drawbacks
Separates integration concerns from the         May increase latency for global use cases
services – decouples the services’ APIs
Global use cases can be changed and             Qualities of the services become coupled to
deployed independently from the services        an extent
Decouples the services from the system’s        API design is an extra step before
clients                                         implementation
    References: [FSA] discusses orchestration in its chapters on Event-Driven Architecture,
Service-Oriented Architecture, and Microservices. [MP] describes orchestration-based
Sagas and its Order Service acts as an Application Service without explicitly naming the
pattern. [POSA4] defines several variants of Facade.

    An Orchestrator, named after the person that assigns musical parts in an orchestra,
takes care of global use cases (those involving multiple services) thus allowing each service
to specialize in its own subdomain and, ideally, forget about the existence of all the other
services. This way the entire system’s high-level logic (which is subject to frequent changes)
is kept (and deployed) together, isolated from usually more complex subdomain-specific
services. Dedicating a layer to global scenarios makes them relatively easy to implement
and debug, while the corresponding development team that communicates with clients
shelters the other narrowly-focused teams from disruptions. The cost of employing an
Orchestrator is both degraded performance when compared to basic Services that rely on
choreography [FSA, MP] and some coupling of the properties of the orchestrated services as
the Orchestrator usually treats every service in the same way.
   An Orchestrator fulfills two closely related roles:
   ●​ As a Mediator [GoF, SAHP] it keeps the states of the underlying components
      consistent by propagating changes that originate in one component to the rest of the
      system. This role is prominent in control software, pervading automotive, aerospace,
      and IoT industries. The Mediator role also emerges as Saga.
   ●​ As a Facade [GoF] it builds high-level scenarios out of smaller steps provided by the
      services or modules it controls. This role is obvious for processing systems where
      clients communicate with the Facade, but it is also featured in control software,
      because sometimes a simple event may trigger a complex multi-component scenario
      managed by the system’s Orchestrator.




    Data processing systems, such as backends, may deploy multiple instances of stateless
Orchestrators to improve stability and performance. In contrast, an Orchestrator in control
software incorporates a high-level view of the system’s state thus it cannot be easily
replicated (as any replicated state must be kept synchronized, introducing delay or
inconsistency in decision-making).
   Performance
     When compared to choreography, orchestration usually worsens latency as it involves
extra steps of communication between the Orchestrator and orchestrated components.
However, the effects should be estimated on case by case basis, as there are exceptions in
at least the following cases:
     ●​ An Orchestrator may cache the state of the orchestrated system, gaining the ability to
        immediately respond to read requests with no need to query the underlying
        components. This is very common with control systems.
     ●​ An Orchestrator may persist a write request, respond to the client, and then start the
        actual processing (similar to the early response optimization in choreography).
        Persistence grants that the request will eventually be completed as it can be
        restarted.
     ●​ An Orchestrator may run multiple subrequests in parallel, reducing latency compared
        to a chain of choreographed events.
     ●​ In a highly loaded or latency-critical system, orchestrated services may establish
        direct data streams that bypass the Orchestrator. A classic example is VoIP where
        the call establishment logic (SIP) goes through an orchestrating server while the
        voice or video (RTP) streams directly between the clients.




    I don’t see how orchestration can affect throughput as in most cases the Orchestrator
can be scaled. However, scaling weakens consistency (or requires centralized locking, with
a chance for a locked use case to hang if the Orchestrator instance which has locked it
crashes) as then no instance of the Orchestrator has exclusive control over the system’s
state.
   Dependencies
    An Orchestrator may depend on the APIs of the services it orchestrates or define SPIs
for them to implement, with the first mode being natural for its Facade [GoF] aspect and the
second one for the Mediator [GoF]:




    If an Orchestrator is added to integrate existing components, it will use their APIs.
    In large projects, where each service gets a separate team, the APIs need to be
negotiated beforehand, and will likely be owned by the orchestrated services.
    Smaller (single-team) systems tend to be developed top-down, with the Orchestrator
being the first component to implement, thus it defines the interfaces it uses.
    Likewise, control systems tend to reverse the dependencies, with their services
depending on the orchestrator’s SPI to provide for polymorphism between the low-level
components. See the chapter on orchestration for more details.


   Applicability
   Orchestrators shine with:
   ●​ Large projects. The partition of business logic into a high-level application
      (Orchestrator) and the multiple subdomain Services it relies on provides perfect code
      decoupling and team specialization.
   ●​ Specialized teams. As an improvement over Services, the teams which develop deep
      knowledge of subdomains will delegate communication with customers to the
      application team.
   ●​ Complex and unstable requirements. The integration layer (Orchestrator) should be
      high-level and simple enough to be easily extended or modified to cover most of the
      customer requests or marketing experiments without much help from the domain
      teams.

   Orchestrators fail in:
   ●​ Huge projects. At least one aspect of complexity is going to hurt. Either the number
      of the subdomain services and the size of their APIs will make it impossible for an
      Orchestrator programmer to find the correct methods to call, or the Orchestrator itself
      will become unmanageable due to the sheer number and length of its use cases.
      This can be addressed by dividing the Orchestrator into a layer of services (resulting
      in Backends for Frontends or Cell-Based Architecture) or multiple layers (often
      yielding a Top-Down Hierarchy). It is also possible to go for the Service-Oriented
      Architecture as that has more fine-grained components.
   ●​ Small projects. The implementation overhead of defining and stabilizing service APIs
      and the performance penalty of the extra network hop may outweigh the extra
      flexibility of having the Orchestrator as a separate system component.
   ●​ Low latency. Any system-wide use case will make multiple calls between the
      application (Orchestrator) and services, with each interaction adding to the latency.


   Relations




   Orchestrator:
   ●​ Extends Services or, rarely, Monolith, Shards, or Layers (forming Layers).
   ●​ Can be merged with a Proxy into an API Gateway, with a Middleware into an Event
      Mediator, or with a Middleware and Adapters into an Enterprise Service Bus.
   ●​ Is a special case (single service) of Backends for Frontends, Service-Oriented
      Architecture or (2-layer) Hierarchy.
   ●​ Is a part of Sandwich.
   ●​ Can be implemented by a Microkernel.


   Variants by transparency
    It seems that an Orchestrator, just like a layer, which it is, can be open (relaxed) or
closed (strict):
   Closed or strict




   A strict or closed Orchestrator isolates the orchestrated services from their users – all the
requests go through the Orchestrator, and the services don’t need to intercommunicate.


   Open or relaxed




   An open Orchestrator implements a subset of system-wide scenarios that require strict
data consistency while less demanding requests go from the clients directly to the underlying
services, which rely on choreography or shared data for communication. Such a system
sacrifices the clarity of design to avoid some of the drawbacks of both choreography and
orchestration:
   ●​ The orchestrator development team, which may be overloaded or slow to respond, is
        not involved in implementing the majority of use cases.
   ●​ Most of the use cases avoid the performance penalty caused by the orchestration.
   ●​ Failure of the Orchestrator does not disable the entire system.
   ●​ The relaxed Orchestrator still allows for synchronized changes of data in multiple
        services, which is rather hard to achieve with choreography.
   Variants by structure (can be combined)
    The orchestration (application [DDD] / integration / composite) layer has several
structural (implementation) options:


   Monolithic




     A single Orchestrator is deployed. This option fits ordinary medium-sized projects but
fails for anything more demanding as the Orchestrator limits throughput, becomes a single
point of failure, and may grow too complex for comfortable development.


   Scaled




     High availability requires multiple instances of a stateless Orchestrator to be deployed. A
Mediator (Saga, writing Orchestrator) may store the current transaction’s state in a Shared
Database to assure that if it crashes there is always another instance ready to take up its
job.
     High load systems also require multiple instances of Orchestrators because a single
instance is not enough to handle the incoming traffic.
Not all data is made equal. For example, an online store has different requirements for reliability of its buyers’
cart contents and the payments. If the current buyers’ carts become empty when the store’s server crashes, that
makes only a minor annoyance (unless it happens repeatedly). However, any financial data loss or a corrupted
money transfer is a real trouble. Therefore, an online store may implement its cart with a simple in-memory
Orchestrator, but should be very careful about the payments workflow, every step of which must be persisted to a
reliable database.

    Layered




    [FSA] describes an option of a layered Event Mediator. A client’s request comes to the
topmost layer of the Orchestrator which uses the simplest (and least flexible) framework. If
the request is found to be complex, it is forwarded to the second layer which is based on a
more powerful technology. And if it fails or requires a human decision then it is forwarded
again to the even more complex custom-tailored orchestration layer.
    That allows the developers to gain the benefits of a high-level declarative language in a
vast majority of scenarios while falling back to hand-written code for a few complicated
cases. This choice is not free as the programmers need to learn multiple technologies,
interlayer debugging is anything but easy, and performance is likely to be worse than that of
a monolithic Orchestrator.
    A similar example is using an API Composer for the top layer, followed by a Process
Manager and a Saga Engine.
   A service per client type (Backends for Frontends)




    If your clients strongly differ in workflows (e.g. OLAP and OLTP, or user and admin
interfaces), implementing dedicated Orchestrators is an option to consider. That both makes
each client-specific Orchestrator smaller and more cohesive than the unified implementation
would be and gives more independence to the teams responsible for different kinds of
clients.
    This pattern is known as Backends for Frontends and has a chapter of its own.


   A service per subdomain (Hierarchy)




    In a large system a single Orchestrator is very likely to become overgrown and turn into a
development bottleneck (see Enterprise Service Bus). Building a hierarchy of Orchestrators
may help [FSA], but that requires the domain itself to be hierarchical.
    The top-level component may even be a Reverse Proxy if no use cases cross
subdomain borders or if the sub-orchestrators employ choreography, resulting in a flat
Cell-Based Architecture. Otherwise it is a tree-like Orchestrator of Orchestrators.
   A service per use case (SOA-style)




    [SAHP] advises for single-purpose Orchestrators in Microservices: each Orchestrator
manages one use case. This enables fine-grained scalability but will quickly lead to
integration hell as new scenarios keep getting added to the system. Overall, such a use of
Orchestrators resembles the task layer of SOA.


   Examples
   An Orchestrator may function in one of the following ways:
   ●​ An API Composer distributes parts of a client request to multiple services for parallel
      execution.
   ●​ A Process Manager splits a request into consecutive steps and oversees their
      execution.
   ●​ A Saga applies a change to multiple services in an “all or nothing” manner.
   ●​ An Integration Service is a full-featured service which utilizes other services while
      providing for its users.
   ●​ Front Controller describes the first service in a Pipeline if it receives notifications from
      other services to know the ongoing status of every request.

   There are also several patterns that have other functions in addition to orchestration:
   ●​ An API Gateway blends an API Composer (orchestrating request) and a Gateway
      (dealing with protocols and logging).
   ●​ An Event Mediator is a Process Manager with Middleware capabilities.
   ●​ An Enterprise Service Bus is an orchestrating Message Bus (multi-protocol
      Middleware).
  API Composer, Remote Facade, Gateway Aggregation, Composed
Message Processor, Scatter-Gather, MapReduce




     API Composer [MP] is a kind of Facade [GoF] which decreases the system’s latency by
translating a high-level incoming message into a set of lower-level internal messages,
sending them to the corresponding services in parallel, waiting for results, and collecting the
latter into a response to the original message. Such a logic may often be defined
declaratively in a third-party tool without writing any low-level code. Remote Facade [PEAA]
is a similar pattern which makes synchronous calls to the underlying components – its goal
is implementing a coarse-grained protocol for the system’s clients, so that a client may
achieve whatever it needs through a single request. Gateway Aggregation is a
generalization of these patterns.
     Composed Message Processor [EIP] disassembles API Composer into smaller
components: it uses a Splitter [EIP] to subdivide the request into smaller parts, a Router
[EIP] to send each part to its recipient, and an Aggregator [EIP] to collect the responses into
a single message. Unlike API Composer, it can also address Shards or Replicas. A
Scatter-Gather [EIP, DDS] broadcasts a copy of the incoming message to each recipient,
thus it lacks a Splitter (though [DDS] seems to ignore this difference). MapReduce [DDS] is
similar to Scatter-Gather except that it summarizes the results received in order to yield a
single value instead of concatenating them.
     If an API Composer needs to conduct sequential actions (e.g. first get user id by user
name, then get user data by user id), it becomes a Process Manager which may require
some coding.
     An API Composer is usually deployed as a part of an API Gateway.
     Example: Microsoft has an article on aggregation.
   Process Manager, Orchestrator




    Process Manager [EIP, LDDD] (referred to simply as Orchestrator in [FSA]) is a kind of
Facade that translates high-level tasks into sequences of lower-level steps. This subtype of
Orchestrator receives a client request, stores its state, runs pre-programmed request
processing steps, and returns a response. Each of the steps of a Process Manager is similar
to a whole task of an API Composer in that it generates a set of parallel requests to internal
services, waits for the results, and stores them for the future use in the following steps or
final response. The scenarios it runs may branch on conditions.
    A Process Manager may be implemented in a general-purpose programming language,
a declarative description for a third-party tool, or a mixture thereof.
    A Process Manager is usually a part of an API Gateway, Event Mediator or Enterprise
Service Bus.
    Example: [FSA] provides several examples.


  (Orchestrated) Saga, Saga Orchestrator, Saga Execution
Component, Transaction Script, Coordinator




     (Orchestrated [SAHP]) Saga [LDDD], Saga Orchestrator [MP] or Saga Execution
Component is a subtype of Process Manager which is specialized in distributed transactions.
Its name comes from epic stories woven from multiple episodes.
     ●​ An Atomically Consistent Saga [SAHP] (which is the default meaning of the term)
        comprises a pre-programmed sequence of {“do”, “undo”} action pairs. When it is run,
        it iterates through the “do” sequence till it either completes (meaning that the
         transaction succeeded) or fails. A failed Atomically Consistent Saga begins iterating
         through its “undo” sequence to roll back the changes that were already made.
     ●​ In contrast, an Eventually Consistent Saga [SAHP] always retries its writes till all of
         them succeed.
     A Saga is often programmed declaratively in a third-party Saga Framework which can be
integrated into any service that needs to run a distributed transaction. However, it is quite
likely that such a service itself is an Integration Service as it seems to orchestrate other
services.
     A Saga plays the roles of both Facade by translating a single transaction request into a
series of calls to the services’ APIs and Mediator by keeping the states of the services
consistent (the transaction succeeds or fails as a whole). Sometimes a Saga may include
requests to external services (which are not parts of the system you are developing).
     A Transaction Script [PEAA, LDDD] is a procedure that executes a transaction, possibly
over multiple data stores [LDDD]. Unlike a Saga, it is synchronous, written in a general
programming language, and does not require a dedicated framework to run. It operates the
data store(s) directly while a Saga usually sends commands to services. A Transaction
Script may return data to its caller.
     Coordinator [POSA3] is a generalized pattern for a component which manages multiple
tasks (e.g. software updates of multiple components) to achieve “all or nothing” results (if
any update fails, other components are rolled back).
     Example: [SAHP] investigates many kinds of Sagas while [MP] has a shorter description.


   Integration (Micro-)Service, Application Service




    An Integration Service is a full-scale service (often with a dedicated database) that runs
high-level scenarios while delegating the bulk of the work to several other services
(remarkably, delegating to a single component forms Layers). Though an Integration Service
usually features both functions of Orchestrator, in a control system its Mediator role is more
prominent while in processing software it is going to behave more like the Facade. A system
with an Integration Service often resembles a shallow Top-Down Hierarchy.
    Example: Order Service in [MP] seems to fit the description.
   (inexact) Front Controller




    Front Controller [SAHP but not PEAA] is the name for the first (client-facing) service of a
pipeline in Choreographed Event-Driven Architecture when that service collects information
about the status of each request it has processed and forwarded down the pipeline. The
status is received by listening for notifications from the downstream services and is readily
available for the Front Controller’s clients, which makes Front Controller resemble Query
Service (Polyglot Persistence) and Application Service.


   API Gateway




    An API Gateway [MP] is a component that not only processes client requests (and
encapsulates an implementation of a client protocol(s)) as a Gateway (a kind of Proxy) but
also splits every client request into multiple requests to internal services as an API
Composer or Process Manager (which are Orchestrators). It is a common pattern for
backend solutions as it does everything necessary to isolate the stable core of the system’s
implementation from its fickle clients. Usually a third-party framework implements and
colocates both its aspects, namely Proxy and Orchestrator, thus simplifying deployment and
improving latency.
    Example: a thorough article from Microsoft.
   Event Mediator




    Event Mediator [FSA] is an orchestrating Middleware. It not only receives requests from
clients and turns each request into a multistep use case (as a Process Manager) but it also
manages the deployed instances of services and acts as a medium which calls them.
Moreover, unlike an ordinary Middleware, it seems to be aware of all of the kinds of
messages in the system and which service each message must be forwarded to, resulting in
overwhelming complexity concentrated in a single component which does not even follow
the principle of separation of concerns. [FSA] recommends building a stack of Event
Mediators from several vendors, further complicating this architecture.
    Example: Mediator Topology in the chapter of [FSA] on Event-Driven Architecture.


   Enterprise Service Bus (ESB)




    Enterprise Service Bus (ESB) [FSA] is an overgrown Event Mediator that incorporates
lots of cross-cutting concerns, including protocol translation for which it utilizes at least one
Adapter per service (just as a Message Bus does). The combination of a central role in
organizations and its complexity was among the main reasons for the demise of Enterprise
Service-Oriented Architecture.
    Example: Orchestration-Driven Service-Oriented Architecture in [FSA], how it is born and
how it dies by Neal Ford.
Evolutions
Employing an Orchestrator has two pitfalls:
●​ The system becomes slower because too much communication is involved.
●​ A single Orchestrator may grow too large and rigid.

There is one way to counter the first point and more than one to solve the second:
●​ Subdivide the Orchestrator by the system’s subdomains, forming Layered Services
   and minimizing network communication.




●​ Subdivide the Orchestrator by the type of client, forming Backends for Frontends.




●​ Add another layer of orchestration.
   ●​ Build a Top-Down Hierarchy.




   Summary
     An Orchestrator distills the high-level logic of your system and keeps it together in a
layer which integrates other components. However, the separation of business logic into two
layers results in much communication which impairs performance.
   Sandwich




   Follow the line of least resistance. Divide where it is loosely coupled.
   Structure: A layer of domain-level services between shared integration and data layers.
   Type: System topology, implementation.
                    Benefits                                       Drawbacks
Supports medium to large codebases              Aggressive optimization is impossible
Multiple specialized development teams          Low fault tolerance
There are many ways to evolve the system
   References: None I know of.

    A Sandwich is a (sub)system midway between Layers and Services. It emerges when a
layered component outgrows its architecture and its middle (domain) layer – which tends to
be both the largest and least cohesive – is divided into subdomains while the application and
data layers remain intact. Another, less common, origin is a (sub)system of (Micro)Services
which becomes so tightly coupled that it needs to be partially merged.
    A Sandwich, named after the shape of its diagram, includes the following components:
    ●​ A shared managing layer which receives client requests and dispatches them to the
         underlying domain-level services. Though this layer may either implement use cases
         as an Orchestrator, forward each client action to a matching service as a Proxy, or do
         both as an API Gateway, it remains the component that ties the entire system
         together.
    ●​ Domain-level services (if distributed) or modules (otherwise) that implement the bulk
         of the system’s business logic and thus contain most of the system’s code.
    ●​ A shared data layer which the upper layer’s services operate on. It may be a
         persistent database or an in-memory application state.
    Sandwiches often occur naturally without being recognized as a distinct architecture. In
fact, I had to make up a name for this system topology.
   Performance
   As domain-level services rarely interact among themselves, the performance of a
Sandwich is similar to that of Layers with the same kind of deployment (components of a
Sandwich may or may not be colocated).




   Dependencies
   The Sandwich’s integration layer depends on every service inside the Sandwich. The
services themselves depend on the data layer.




   Having two shared layers provides three options for invoking the domain components:
   ●​ The most common approach is orchestration by the integration layer.
   ●​ Data-centric domains may rely on data change notifications.
   ●​ Choreography via publish/subscribe is rare because it is inferior to the other two
      options:
      ○​ It is not enough to decouple the subdomain services which are already bound
          together by the shared data layer.
      ○​ Publish/subscribe requires additional libraries and setup, while the data store,
          which often supports notifications, is already in place.
      ○​ Furthermore, orchestration allows for much better control over use case logic and
          error handling than choreography.


   Applicability
   Sandwich fits:
   ●​ Medium-sized projects with complex domain logic. The subdivision of the domain
      layer keeps the code complexity under control and supports development by multiple
      teams with little increase of operational burden.
   ●​ Rapid development of ordinary systems. If you don’t face any challenging forces, you
      should keep your architecture simple and stupid but still flexible – which is the
      pragmatic Sandwich. You will be able to evolve it in the future if needed.
    ●​ Data-centric domains. This architecture allows all the services to work on the same
       dataset, each reading and writing the parts that are involved in its business logic.

    Sandwich does not help:
    ●​ Projects with a large number of use cases. As the integration layer remains
       monolithic, it still can grow out of control, requiring the system to transform into
       Layered Services.
    ●​ Huge systems. Both the integration and data layers are cumbersome in that case.
    ●​ Demanding forces. The Sandwich architecture is a jack of all trades, master of none.
       In general, it is an average backend, and is neither highly elastic, flexible, nor low
       latency.


    Relations




    Sandwich:
    ●​ Is a system in transition between Layers and Services.
    ●​ Is Layers with a middle layer split into services or Services sandwiched between
       layers.
    ●​ May implement a Monolith or service.
    ●​ Often provides the internals of a Cell.
    ●​ Includes a Shared Repository and an Orchestrator and/or Proxy.

A Cell encapsulates several services so that they can be treated as a single entity with the goal of reducing the
number of top-level system components. Typically, interdependent and closely communicating services are
clustered into a single Cell, predisposing the Cell’s internals for further merging to reduce the communication
overhead and the amount of boilerplate code. Such a scenario often results in a Sandwich trapped inside a Cell.


    Examples
   Though most real-world Sandwiches stay beneath the radar as non-standard
architectures, there are two well-documented and highly specialized occurrences of this
topology in data-centric domains and a few less stringent generic cases:
   ●​ Blackboard System describes how specialized algorithms cooperate to try solving a
        non-deterministic problem.
   ●​ Space-Based Architecture runs multiple instances of services co-located with a
        distributed in-memory data store.
   ●​ Service-Based Architecture comprises large services that often share a database.
   ●​ Nanoservices is a system of functions deployed to a cloud.
   ●​ Command Query Responsibility Segregation uses different models for read-write and
      read-only scenarios.
   ●​ Replicated Load-Balanced Services are identical instances of a stateless service that
      access a shared database.


   Blackboard System




    Some domains are complex and ill-structured: there is only a vague understanding of
how the inputs relate to outputs, therefore you cannot write a single algorithm to solve it. If
you are lucky to have a huge labeled dataset, you can attempt training a neural network. If
there are not so many examples, you are in trouble.

    Blackboard Systems [POSA1, POSA4] were invented half a century ago to tackle
non-deterministic problems: speech or image recognition, X-ray crystallography of proteins,
or even tracking enemy submarines or stealth aircraft. In these cases inputs are noisy and
scarce and outputs can vary indefinitely, therefore one must go through trial and error
proposing, refining, and comparing many possible solutions to arrive at something plausible.
    The system consists of:
    ●​ A blackboard – a shared data store that contains all the current knowledge about the
       problem, namely inputs and hypotheses. It is subdivided into abstraction levels which
       range from the original inputs through multiple intermediate representations to the
       output data structure. Each level usually contains multiple solution attempts.
    ●​ Knowledge sources – independent, specialized components that process data from a
       lower level to create a higher-level hypothesis. For example, in voice recognition, a
       knowledge source may read a sound wave and write a letter which that wave
       encodes. Another knowledge source may read letters and output English words,
       while another one tries to find French words. And the final one collects words into
       sentences.
    ●​ A control – a scheduler that assigns processor time to knowledge sources. It
       balances the quality and speed of the solution attempts based on the current
       progress and remaining time.

   This architecture makes best use of every system layer:
   ●​ The control is required to prune the exponential growth of possible solutions because
      there are not enough system resources to check all of them.
   ●​ The independent knowledge sources are easy to add or remove, allowing the
      developers to try various algorithms without touching other components.
   ●​ The blackboard enables the cooperation of knowledge sources, each of which is
      limited to a small part of the overall solution.


   Space-Based Architecture




    Space-Based Architecture [SAP, FSA] is an extremely elastic alternative to
Microservices which works well for data-centric domains. Each processing unit – a
domain-level service – is co-located with an in-memory replica of the entire system’s data,
which makes both data access and creation of new instances of processing units blazingly
fast. As is common for Sandwiches, processing units can be orchestrated by the processing
grid or they can subscribe to changes in the shared data grid, this architecture being flexible
enough to allow for choosing a communication paradigm on per request basis.

   Aside from processing units, which contain the main business logic, Space-Based
Architecture involves:
   ●​ A messaging grid which is a Proxy (combination of Gateway, Dispatcher, and Load
       Balancer) that receives, preprocesses, and persists client requests. Simple requests
       are forwarded to the least loaded processing unit while anything complicated goes to
       the processing grid.
   ●​ A processing grid is an optional Orchestrator which manages multi-step workflows for
       complicated requests that involve branching and error handling.
   ●​ A data grid is a distributed in-memory data store. It is built of caching Mesh nodes
       which are co-located with instances of processing units, making the data store
       access extremely fast. However, the speed and scalability is paid for with stability –
       any data in memory is prone to disappearing. Therefore the data grid backs up all the
       changes to a slower persistent database.
   ●​ A deployment manager is a Middleware that creates and destroys instances of
       processing units (which are paired to the nodes of the data grid), just like Service
       Mesh does for Microservices (which are paired to Sidecars). However, in contrast to
       Service Mesh, it does not provide a messaging infrastructure because processing
       units communicate by sharing data via the data grid, not by sending messages.

    As Space-Based Architecture runs every component in a Mesh, it avoids the fault
tolerance and database performance drawbacks inherent to Sandwich, trading them for
possibility of write conflicts when multiple clients cause changes to the same piece of data
simultaneously.


   Service-Based Architecture




    Service-Based Architecture [FSA but not DEDS] is the most pragmatic and loosely
defined of topologies based on Services (hence the name). In a basic Service-Based
Architecture the subdomain services are integrated by a User Interface layer, usually a
Frontend, and there is a single Shared Database. However, as there are no written rules for
Service-Based Architecture, multiple databases or finer-grained GUIs may be used for
programmers’ convenience, disintegrating the Sandwich topology for the sake of less
coupled Layered Services.




   Nanoservices




     Nanoservices is another loosely defined architecture built of single-purpose functions
(FaaS) individually deployed to the cloud. It is highly elastic and relies on a cloud provider for
operational support, saving costs for small businesses.
     As a single nanoservice is too small to implement a use case, there must be an
integration layer that receives client or user requests, runs several nasoservices to execute
it, and returns a response. The integration layer may be a Frontend, API Gateway, an Event
Mediator for orchestrated Nanoservices, or an ordinary Gateway that initiates a pipelined
scenario and receives its response from a choreographed system.
    As each nanoservice is stateless, for the system to be stateful there must be a data
store. And as each nanoservice can do only one thing (either read, write, or search), the
data store must be shared to be of any use.
    Please note how a fine-grained decomposition of business logic necessarily results in a
Sandwich architecture.


   Command Query Responsibility Segregation (CQRS)




     Command Query Responsibility Segregation (CQRS) is a principle which calls for
separation of components that process commands (requests that change the system’s data)
and queries (requests that analyze the data). The subdivision necessarily happens at the
domain (model) level, resulting in separate Write Model (Command Model) and Read Model
(Query Model, Thin Read Layer). In the simplest case the data layer is kept monolithic, as
shown in the diagram above.
     CQRS helps decouple the logic-heavy object-oriented code which maintains data
consistency and business constraints during editing data records from the search and
aggregation code that needs direct database access to run complex SQL queries. If that is
not enough, it is possible to trade complexity for performance by employing specialized
databases: OLTP for use with the Write Model and OLAP for the Read Model, as described
in the corresponding section of the Layered Services chapter:
   (inexact) Replicated Load-Balanced Services, Lambdas




    Replicating a system’s domain tier along the sharding axis also results in a Sandwich-like
topology, albeit with altered properties: while the original Sandwich’s subdivision of the
codebase along the subdomain axis allows for multiteam development and easy integration
of new functionality, replication along the sharding axis only makes it simple to add or
remove instances of the middle tier as the system load changes.
    Replicated Load-Balanced Services [DDS] is the general name for running multiple
instances of a stateless service that share a database and run under a Load Balancer.
Lambdas is a synonym for a similar setup from cloud computing providers (see also
Nanoservices).


   Evolutions
   The components of a Sandwich provide plenty of ways to alter the system, with unique
evolutions detailed in Appendix E:


   Primary evolutions
   Some evolutions involve the system’s domain logic or its topology:
   ●​ The domain-level services are independent enough to be easily added or removed.
   ●​ In most cases they share technologies, allowing for splitting or merging of the
      services.




   ●​ If the services are found to be strongly coupled, they can be merged into a monolithic
      layer, likely to be subdivided in a better way later on.




   ●​ Alternatively, the subdomains can be further decoupled.




   Evolutions of the data layer
   If the data layer becomes a performance bottleneck, it can be split as a Shared
Repository:
   ●​ Shard the database if its records are mutually independent or replicate it if it is the
       read traffic which overloads the system.
   ●​ Apply Space-Based Architecture if elasticity is more important than consistency.
   ●​ Divide the data into databases, private to the domain-level services, thus
       transforming the system into Orchestrated Services.
   ●​ Deploy specialized data stores (Polyglot Persistence).


   Evolutions of the application layer
   If the integration layer contains use cases and becomes cumbersome, it should be
subdivided following the evolutions of Orchestrator:
   ●​ Into Services if the use cases cluster around subdomains.
   ●​ Into Backends for Frontends if the system serves several kinds of clients.
   ●​ Into Layers if some use cases are simple while others are complicated.
   ●​ Into a Hierarchy if the use cases include both generic and specialized logic.
   Summary
   Sandwich is a pragmatic architecture midway between Layers and Services. It combines
simplicity and flexibility, avoiding unnecessary effort for the present while retaining many
paths to evolve in the future.
        Part 4. Fragmented metapatterns
    There are several topologies with no system-wide layers. Some of them incorporate two
or three orthogonal domains which vary in abstractness to the extent that a service (limited
to a subdomain) of one domain acts as a layer for another domain.


   Layered Services




   Layered Services is an umbrella metapattern which highlights implementation details of
Services, Pipeline, or Monolith.
   Includes: Orchestrated Three-Layered Services, Choreographed Two-Layered Services,
and Command Query Responsibility Segregation (CQRS).


   Polyglot Persistence




    Polyglot Persistence is about using multiple data stores which differ in roles or
technologies. Each of the upper-level components may have access to any data store. Each
data store is a Shared Repository.
    Includes: specialized data stores, private and shared databases, data file, and Content
Delivery Network (CDN); read-only replicas, Reporting Database, CQRS View Database,
Memory Image, Query Service, search index, historical data, and Cache-Aside.
   Backends for Frontends




   Backends for Frontends feature a service (BFF) for each kind of the system’s client. A
BFF may be a Proxy, Orchestrator, or both. Each BFF communicates with all the
components below it. The pattern looks like multiple Proxies or Orchestrators deployed in
parallel.
   Includes: Layered Microservice Architecture.


   Service-Oriented Architecture




    SOA comprises three or four layers of services, with each layer making a domain. The
upper layer contains Orchestrators which are often client-specific, just like BFFs. The second
layer incorporates business rules and is divided into business subdomains. The lower
layer(s) are libraries and utilities, grouped by functionality and technologies. Any component
may use (orchestrate) anything below it.
    Includes: distributed monolith, enterprise SOA, and Domain-Oriented Microservice
Architecture (DOMA).
   Hierarchy




    Some domains allow for hierarchical composition where the functionality is spread over a
tree of components.
    Includes: Orchestrator of Orchestrators, Presentation-Abstraction-Control (PAC) and
Hierarchical Model-View-Controller (HMVC), Bus of Buses, and the WSO2 version of
Cell-Based (Microservice) Architecture (Services of Services).
   Layered Services




   Cut the cake. Divide each service into layers.
   Structure: Subdomain services divided into layers.
   Type: Implementation of Services, Pipeline, or Monolith.

     Layered Services is an umbrella architecture for common implementations of systems of
Services. It does not introduce any special features as the layers are completely
encapsulated by the service which they belong to. Still, as the services may communicate at
different layers, there are a couple of things to learn by exploring the subject matter.


   Performance
    Layered Services are similar to Services performance-wise: use cases that involve a
single service are the fastest, those that need to synchronize states of multiple services are
the slowest.
    Remarkable features of Layered Services include:
   ●​ Independent scaling of the layers inside the services. It is common to have multiple
      instances (with the number varying from service to service and changing dynamically
      under load) of the layers that contain business logic while the corresponding data
      layers (databases) are limited to a single instance.




   ●​ The option to establish additional communication channels between the lower layers
      in order to drive CQRS databases (read/write replicas of the same database) or
      CQRS Views (cached subsets of data from other services) [MP].




   Variants
   Layered Services vary in the number of layers and in the layer through which the
services communicate:
   ●​ In Orchestrated Three-Layered Services the application layer of any service may call
       the same layer in other services.
   ●​ In Choreographed Two-Layered Services the domain layers of services are
       assembled into a Pipeline.
   ●​ Command Query Responsibility Segregation streams changes from a transactional
       to an analytical database.
   Orchestrated Three-Layered Services




     Likely the most common backend architecture has three layers: application, domain, and
infrastructure [DDD]. The application layer orchestrates the domain layer.
     If such an architecture is divided into services, each of them receives a part of every
layer, including application, which means that now there are as many Orchestrators as
services. Each Orchestrator implements the API of its service by integrating (calling or
messaging into) the domain layer of its service and the APIs of other services, which makes
all the Orchestrators interdependent:


   Dependencies
    The upper (application) layer of each service orchestrates both its middle (domain) layer
and the upper layers of other services, resulting in mutual orchestration and
interdependencies.




   The good thing is that the majority of the code belongs to the domain layer which
depends only on its service’s database. The bad thing is that changes in the application of
one service may affect the application layers of all of the other services.


   Relations
   Three-layered services:
   ●​ Implement Services.
   ●​ Are derived from Layers and Services.
   ●​ Have multiple Integration (sub)Services (Orchestrators).
   Evolutions
   Orchestrated Layered Services may become coupled, which is resolved either by
merging their layers:
   ●​ A part of or the whole application layer can be merged into a shared Orchestrator.
   ●​ Some or all the databases can be united into a Shared Database or shared as
      Polyglot Persistence.
   ●​ Both the application and data layers can be merged into a Sandwich.
   or by building derived datasets:
   ●​ A CQRS View inside a service aggregates any events from other services which its
       host is interested in.
   ●​ A dedicated Query Service captures the whole system’s state by subscribing to
       events from all the services.




   If a service becomes too large:
   ●​ Its middle layer can be split, resulting in a Sandwich or Cell.




   Choreographed Two-Layered Services




     If there is no orchestration, there is no role for the application layer. Choreographed
systems are made up of services that implement individual steps of request processing. The
sequence of actions (integration logic) which three-layered systems put in the Orchestrators
now moves to the graph of event channels between the services. This means that with
choreography the high-level part of the business logic (use cases) exists outside of the code
for the system’s constituent services.
   Dependencies
   Dependencies are identical to those of a Pipeline or choreographed Services except that
each service also depends on its database.


   Relations
   Two-layered services:
   ●​ Implement Pipeline.
   ●​ Are derived from Layers and Pipeline.


   Evolutions
   If Choreographed Layered Services become coupled:
   ●​ The business logic of two or more services can be merged together, resulting in
       Polyglot Persistence.
   ●​ Some databases can be united into a Shared Database or shared as Polyglot
       Persistence.




   CQRS Views or a Query Service are also an option:




   An overgrown service can be:
   ●​ Split in two
   Command Query Responsibility Segregation (CQRS)




    Command Query Responsibility Segregation (CQRS) [MP, LDDD] is, essentially, the
division of a layered application or a service into two (rarely more) services, one of which is
responsible for write access (handling commands) to the domain data while the other(s) deal
with read access (queries), thus creating a data pipeline (see the diagram below). Such an
architecture makes sense when the write and read operations don’t rely on a common vision
(model) of the domain, for example, writes are individual changes (OLTP) that require
cross-checks and validation of input while reads show aggregated data (OLAP) and may
take long time to complete (meaning that the forces for the read and write paths differ). If
there is nothing to share in the code, why not separate the implementations?




     This separation brings in the pros and cons of Services: commands and queries may
differ in technologies (including schemas or even kinds of the databases) and forces, and
even be developed by separate teams, at the expense of consistency (database replication
delay) and increasing the system’s complexity. In addition, for read-heavy applications the
read database(s) is easy to scale.
   CQRS has the following variations:
   ●​ The database may be shared, commands and queries may use dedicated
      databases, or the read service may maintain a Memory Image / Materialized View fed
      by events from the write service (as in other kinds of Layered Services).
   ●​ Data replication may be implemented as a pipeline between the databases (based on
      nightly snapshots or log-based replication) or a direct event feed from the OLTP code
      to the OLAP database.




   It is noteworthy that while ordinary Layered Services usually communicate through their
upper-level components that drive the use cases, a CQRS system is held together by
spreading data changes through its lowest layer.
   Examples: Martin Fowler has a short article and Microsoft a longer one.


   Dependencies
    Each backend depends on its database (its technology and schema). The OLTP to
OLAP data replication requires an additional dependency that comes from the way the
replication is implemented:




   Relations
   CQRS:
   ●​ Implements Monolith (a whole system or a single service).
   ●​ Is derived from both Layers and Pipeline.
   ●​ Is a development of Polyglot Persistence.
Evolutions
●​ You will usually need a Reverse Proxy or an API Gateway to segregate commands
   from queries.
●​ If the commands and queries become intermixed, the business logic can be merged
   together but the databases are left separate, resulting in Polyglot Persistence.
●​ Both read and write backends can be split into Layers or Services (yielding Cells).
●​ Applying Space-Based Architecture may further improve performance.
●​ Multiple schemas or even kinds of OLAP databases can be used simultaneously
   (Polyglot Persistence).




Summary
Layered Services is an umbrella pattern that conjoins:
●​ Three-Layered Services where each service orchestrates other services.
●​ Two-Layered Services that form a Pipeline.
●​ CQRS that separates the read and write request processing paths.
    Polyglot Persistence




    Unbind your data. Use multiple specialized data stores.
    Known as: Polyglot Persistence.
    Structure: A layer of data services used by higher-level components.
    Type: Extension component, derived from Shared Repository.
                    Benefits                                     Drawbacks
Performance is fine-tuned for various data     The peculiarities of each data store need to
types and use cases                            be learned
Less load on each data store                   Muсh more work for the DevOps team
The data stores may satisfy conflicting forces More points of failure in the system
                                               Consistency is hard or slow to achieve
    References: The original and closely related CQRS articles from Martin Fowler, chapter 7
of [MP], chapter 11 of [DDIA] and much information dispersed all over the Web.

     You can choose a dedicated technology for each kind of data or pattern of data access in
your system. That improves performance (as each data store engine is optimized for a few
use cases), distributes load between the data stores, and may solve conflicts between forces
(like when you need both low latency and large storage). However, you may need to hire
several experts to get the best use of and to support the multiple data stores, especially if
those are full-featured databases. Moreover, having your data spread over multiple data
stores makes it the application’s responsibility to keep the data in sync (by implementing
some kind of distributed transactions or making sure that the clients don’t get stale data).

A database is a complex service which provides both data storage and such high-level functionality as
transactions and analytical queries. A data store is anything where data can be placed and retrieved: a shared
memory, file system, cloud storage, or a database. Though this chapter mostly deals with databases, several
patterns which it discusses pertain to non-database storage.
   Performance
   Polyglot Persistence aims at improving performance through the following means:
   ●​ Optimize for specific data use cases. It is impossible for a single database to be good
      at everything.
   ●​ Redirect read traffic to read-only database replicas. The write-enabled leader
      database then processes only the write requests.
   ●​ Cache any frequently used data in a fast in-memory data store to let the majority of
      client requests be served without hitting the slower persistent storage.
   ●​ Build a view of the states of other services in the system to avoid querying them.
   ●​ Maintain an external index or Memory Image for use with tasks that don’t need the
      history of changes.
   ●​ Purge old data to a slower storage.
   ●​ Store read-only sequential data as files, often close to the end users who download
      them.

    Beware that the read-write separation introduces a replication lag [MP] which is a
headache when both data consistency and responsiveness are important for the system’s
clients.


   Dependencies
   In general, each service depends on all of the data stores which it uses. There may also
be an additional dependency between the data stores if they share a dataset (one or more
data stores are derived).




   Applicability
   Polyglot Persistence helps:
   ●​ High load and low latency projects. Specialized Databases shine when given fitting
      tasks. Caching and Read-Only Replicas take the load off the main database.
      External Search Indices may occasionally save the day as well.
   ●​ Event sourcing and event collaboration. A Memory Image maintains the current state
      of an event-sourced component. A CQRS View aggregates domain events to provide
      its host service with whatever data from other subdomains it may need to use.
   ●​ Conflicting forces. An instance of a stateless service inherits many of the qualities of
      the data store which it accesses for any given request it is processing. When there
      are several data stores, the qualities (e.g. latency) of a service instance may vary
      from request to request, depending on which data store is involved.
   Polyglot Persistence may harm:
   ●​ Small projects. Properly setting up and maintaining multiple databases is not that
      easy.
   ●​ High availability. Each data store which your system uses will tend to fail in its own
      crazy way.
   ●​ User experience. For systems with read-write database separation the replication lag
      between the databases will make you choose between reading changes from the
      leader (write database), adding synchronization code to your application to wait for
      the read database to be updated, and risking returning outdated results to the users.


   Relations




   Polyglot Persistence:
   ●​ Extends Monolith, Shards, Layers, or Services.
   ●​ Is derived from Layers (the persistence layer) or Shared Repository.
   ●​ Variants with derived databases have an aspect of Pipeline and are closely related to
      CQRS.


   Examples with independent storage
    Many cases of Polyglot Persistence use multiple data stores just because there is no
single technology that matches all the application’s needs. The data stores used are filled
with different subsets of the system’s data:
    ●​ Each service may have its own private data while another dataset is shared.
    ●​ Specialized databases that differ in storage and analytical technologies may be used.
    ●​ Many kinds of data can be stored as files.
   Private and Shared Databases




   If several services or shards become coupled through a subset of the system’s data, that
subset can be put into a separate database which is accessible to all the participants. All the
other data remains private to the shards or services.


   Specialized Databases




    Databases vary in their optimal use cases. You can employ several different databases
to achieve the best performance for each kind of data that you persist.


   Data File, Content Delivery Network (CDN)




     Some data is happy to stay in files. Web frameworks load web page templates from OS
files and store images and videos in a Content Delivery Network (CDN) which replicates the
data all over the world so that each user downloads the content from the nearest server
(which is faster and cheaper).
   Examples with derived storage
     In other cases there is a single writable data store (called system of record [DDIA]) which
is the main source of truth from which the other data stores are derived. The primary reason
to use several data stores is to relieve the main database of read requests and maybe
support some additional qualities: special kinds of queries, aggregation for materialized and
CQRS views, full text search for text indices, huge dataset size for historical data, or high
performance for an in-memory cache.
     The updates to the derived data stores may come from:
     ●​ the main database as Change Data Capture (CDC) [DDIA] (a log of changes),
     ●​ the application after it changes the main data store (see caching strategies below),
     ●​ another service as an event stream [DDIA, MP],
     ●​ a dedicated indexer that periodically crawls the main data store or web site.
   Read-Only Replicas




     Multiple instances of the database are deployed and one of them is the leader [DDIA]
instance which processes all writes to the system’s data. The changes are then replicated to
the other instances (via Change Data Capture (CDC)) which are used for read requests.
Distributing workload over multiple instances increases maximum read throughput which the
system is capable of, as the database is usually the system’s bottleneck. Having several
running replicas greatly improves reliability and allows for nearly instant recovery of
database failures as any replica may quickly be promoted to the leader role to serve write
traffic.


   Database Cache, Cache-Aside




    Database queries are resource-heavy while databases scale only to a limited extent.
That means that a highly loaded system benefits from bypassing its main database in as
many queries as possible, which is usually achieved by storing recent queries and their
results in an in-memory data store (Cache-Aside). Each incoming query is first looked for in
the fast cache, and if it is found then you are lucky to get the result immediately without
having to consult the main database.
    Keeping the cache consistent with the main database is the hard part. There are quite a
few strategies (some of them treat the cache as a Proxy for the database): write-through,
write-behind, write-around and refresh-ahead.


   Memory Image, Materialized View




   Event sourcing (of Event-Driven Architecture or Microservices) is all about changes. A
service persists only changes to its data instead of its current data. As a result, the service
needs to aggregate its history into a Memory Image (Materialized View [DDIA]) by loading a
snapshot and replaying any further events to rebuild its current state (which other
architectural styles store in databases) to start operating.


  Reporting Database, CQRS View Database, Event-Sourced View,
Source-Aligned (Native) Data Product Quantum (DPQ) of Data Mesh




    It is common wisdom that a database is good for either OLTP (transactions) or OLAP
(queries). Here we have two databases: one optimized for commands (write traffic protected
with transactions) and another one for complex analytical queries. The databases differ at
least in their schemas (the OLAP schema is optimized for queries) and often vary in type
(e.g. SQL vs NoSQL).
    A Reporting Database (or Source-Aligned (Native) Data Product Quantum of Data Mesh
[SAHP]) derives its data from a write-enabled database in the same subsystem (service)
while a CQRS View [MP] or Event-Sourced View [DEDS] is fed a stream of events from
another service from which it filters the data relevant to its owner. This way a CQRS View
lets its host service query (its replica of) the data that originally belonged to other services.
  Query Service, Front Controller, Data Warehouse, Data Lake,
Aggregate Data Product Quantum (DPQ) of Data Mesh




     A Query Service [MP] (or Aggregate Data Product Quantum of Data Mesh [SAHP])
subscribes to events from several full-featured services and aggregates them into its data
store, making it a CQRS View of several services or even the whole system. If any other
service or a data analyst needs to process data which belongs to multiple services, it
retrieves it from the Query Service which has already joined the data streams and
represents the join in a convenient way.
     A Front Controller [SAHP but not PEAA] is a Query Service embedded in the first
(user-facing) service of a Pipeline. It collects status updates from the downstream
components of the Pipeline to track the state of every request being processed by the
Pipeline.
     Data Warehouse [SAHP] and Data Lake [SAHP] are analytical data stores that connect
directly to and import all the data from the operational (main) databases of all the system’s
services. A Data Warehouse transforms the imported data into its own unified schema while
a Data Lake stores the imported data in its original format(s).


   External Search Index




    Some domains require a kind of search which is not naturally supported by ordinary
database engines. Full text search, especially NLP-enabled, is one such case. Geospatial
data may be another. If you are comfortable with your main data store(s), you can set up an
External Search Index by deploying a product dedicated to the special kind of search that
you need and feeding it updates from your main data store.
    Alternatively, you may just need a way to quickly search through text documents or
videos stored in a file system or in a cloud, which requires some kind of index.
   Historical Data, Data Archiving




   It is common to store the history of sales in a database. However, once a month or two
has passed, it is very unlikely that the historical records will ever be edited. And though they
are queried on very rare occasions, like audits, they still slow down your database. Some
businesses offload any data older than a couple of months to a cheaper archive storage
which does not allow for changing the data and has limited query capabilities. That helps
keep the main datasets small and fast.


   Evolutions
   Polyglot Persistence with derived storage can often be made subject to CQRS:
   ●​ The service that uses the read and write databases is split into separate read and
      write services.




   Summary
    Polyglot Persistence employs several specialized data stores to improve performance,
often at the cost of eventual data consistency or implementing transactions in the
application.
   Backends for Frontends (BFF)




    Hire a local guide. Dedicate a service for every kind of client.
    Known as: Backends for Frontends (BFF), Layered Microservice Architecture.
    Structure: A layer of integration services over a shared layer of core services.
    Type: Extension component, derived from Orchestrator and/or Proxy.
                    Benefits                                       Drawbacks
Clients become independent in their              No single place for cross-cutting concerns
protocols, workflows and, to an extent,
qualities
A specialized team and technology per client More work for the DevOps team
may be employed
The multiple Orchestrators are smaller and
more cohesive than a universal one would be
    References: The original article, a smaller one from Microsoft, and an excerpt from [MP].
Here are the reference diagrams from WSO2 (notice multiple Microgateway + Integration
Microservice pairs).

    If some aspect(s) of serving our system’s clients strongly vary by client type (e.g. OLAP
vs OLTP requests, user vs admin privileges, buyer vs seller vs customer support roles), it
makes sense to use a dedicated component (the titular Backend for Frontend or BFF) per
client type to encapsulate that variation. Protocol variations call for multiple Proxies,
workflow variations – for several Orchestrators, both coming together – for API Gateways or
Proxy + Orchestrator pairs. It is even possible to vary the BFF’s programming language on a
per client basis. The drawback is that once the clients get their dedicated BFFs it becomes
hard to share a common functionality between them, unless you are willing to add yet
another new utility service (that will strongly smell of SOA) or a layer that can be used by
each of them.


   Performance
     As the multiple Orchestrators of BFF don’t intercommunicate, the pattern’s performance
is identical to that of an Orchestrator: it also slows down request processing in the general
case but allows for several specific optimizations, including direct communication channels
between the orchestrated services.


   Dependencies
   Each BFF depends on all the services which it uses (usually every service in the
system). The services themselves are likely to be independent, as is common in
orchestrated systems.




   Applicability
   Backends for Frontends are good for:
   ●​ Multiple client protocols. Deploying a Gateway per protocol hides the variation from
      the underlying system.
   ●​ Multiple UIs. When you have one team per UI, each of them may want to have an
      API which they feel comfortable with.
   ●​ Drastically different workflows. Let each client-facing development team own a
      component and choose the best fitting technologies and practices.

   Backends for Frontends should be avoided when:
   ●​ The clients are mostly similar. It is hard to share code and functionality between
      BFFs. If the clients have much in common, the shared aspects either find their place
      in a shared monolithic layer (e.g. multiple client protocols call for multiple Gateways
      but a shared Orchestrator) or are duplicated. BFF may not be the best choice – use
      OOD (conditions, factories, strategies, and inheritance) instead to handle the clients’
      differences within a single codebase.
   Relations




   Backends for Frontends:
   ●​ Extends Services or rarely Monolith, Layers, or Shards.
   ●​ Is derived from a client-facing extension pattern: Gateway, Orchestrator, API
      Gateway, or Event Mediator.


   Variants
   Backends for Frontends vary according to the kind of component that gets dedicated to
each client:
   ●​ A Proxy per client when clients differ in protocols.
   ●​ An Orchestrator or Event Mediator per client for different client roles and use cases.
   ●​ A Proxy + Orchestrator pair or an API Gateway when clients differ in both protocols
       and roles.


   Proxies




    Dedicating a Gateway per client is useful when the clients differ in the mode of access to
the system (protocols / encryption / authorization) but not in workflows.
   Orchestrators




   An Orchestrator per client makes sense if the clients use the system in completely
unrelated ways, e.g. a shop’s customers have little to share with its administrators.


   Proxy + Orchestrator pairs




    Clients vary in both access mode (protocol) and workflow. Orchestrators or Proxies may
be reused if some kinds of clients share only the protocol or application logic.
   API Gateways




   Clients vary in access mode (protocol) and workflow and there is a third-party API
Gateway framework which seems to fit your requirements off the shelf.
   Multiple API Gateways match the literal meaning of Backends for Frontends – each UI
team (backend, mobile, desktop; or end-device-specific teams) gets some code on the
backend side to adapt the system’s API and protocols to its needs by building a new,
probably higher-level specialized API with a convenient transport.


   Event Mediators




   [FSA] mentions that multiple Event Mediators may be deployed in Event-Driven
Architecture to split the codebase and improve stability.
   Evolutions
   BFF-specific evolutions aim at sharing logic between the BFFs:
   ●​ The BFFs can be merged into a single Orchestrator if their functionality becomes
      mostly identical.
   ●​ A shared orchestration layer with common functionality may be added for use by the
      BFFs.
   ●​ A layer of Integration Services under the BFFs simplifies them by providing shared
      high-level APIs for the resulting Cells.
   ●​ Sidecars (of Service Mesh) are a way to share libraries among the BFFs.




   Summary
    Backends for Frontends assigns a Proxy and/or an Orchestrator per each kind of a
system’s client to encapsulate client-specific use cases and protocols. The drawback is that
there is no good way for sharing functionality between the BFFs.
   Service-Oriented Architecture (SOA)




   The whole is equal to the sum of the parts. Distributed Object-Oriented Design.
   Known as: Service-Oriented Architecture (SOA), Segmented Architecture.
   Structure: Usually three layers of services where each service can access any other
service in its own or lower layers.
   Type: System topology, derived from Layers.
                    Benefits                                     Drawbacks
Supports huge codebases                        Very hard to debug
Multiple development teams and technologies Hard to test as there are many dependencies
Forces may vary between the components         Very poor latency
Deployment to dedicated hardware               Very high DevOps complexity
Fine-grained scaling                           The teams are highly interdependent
   References: [FSA] has a chapter on Orchestration-Driven (Enterprise) Service-Oriented
Architecture. [MP] mentions Distributed Monolith. There is also much (though somewhat
conflicting) content over the Web.

    Service-Oriented Architecture looks like the application of modular or object-oriented
design followed by distribution of the resulting components over a network. The system
usually contains three (rarely four) layers of services where every service has access to all
the services below it (and sometimes some within its own layer). The services stay small, but
as their number grows it becomes hard for programmers to keep in mind all the API methods
and contracts available for use by their component. Another issue originates from the idea of
reusable components – multiple applications, written for different clients with varied
workflows, require the same service to behave in (subtly) different ways, either causing its
API to bloat or else impairing its usability (which means that a new customized duplicate
service will likely be added to the system). On top of that, request processing is slow
because there is much interservice communication. Teams are interdependent as any use
case involves many services, each owned by a dedicated team. Testability is poor because
there are too many moving (and being independently updated!) parts. The OOP’s
foundational idea of reuse failed in practice, but its child architecture, namely SOA, still
survives in historical environments.
    Even though SOA fell from grace and is rarely seen in modern projects, it may soon be
resurrected by low-code and no-code frameworks for serverless systems (e.g.
Nanoservices) – it has everything ready: code reuse, granular deployment, and elastic
scaling.


   Performance
   SOA is remarkable for its poor latency which results from extensive communication
between its distributed components. There is hardly any way to help that as processing a
request usually involves many services from all the layers.
   Nevertheless, this pattern allows for good throughput as its stateless components can be
scaled individually, leaving the system’s scalability to be limited only by its databases,
Middleware … and funding.


   Dependencies
   Each service of each layer depends on everything it uses. As a result, development of a
low-level (utility) component may be paralyzed because too many services already use it,
thus no changes are welcome. Hence, the team writes a new version of their utility as a new
service, which defeats the very idea of component reuse which SOA was based on.




   Applicability
   Service-Oriented Architecture is useful in:
   ●​ Huge projects. Many teams can be employed, each handling a moderate amount of
      code. Yet, dependencies between the teams and the combined length of the APIs in
      the system may stall the development anyway.
   ●​ A system of specialized hardware devices. If there is a lot of different hardware
      interacting in complex ways, the system may naturally fit the description of SOA.
      Don’t fight this kind of Conway’s law.

   Service-Oriented Architecture hurts:
   ●​ Fast-paced projects. Any feature requires coordination of multiple teams, which is
      hard to achieve in practice.
   ●​ Latency-sensitive domains. Over-distribution means too much messaging which
      causes too high latency.
   ●​ High availability systems. Components may fail. The failure of a lower-level
      component is going to stall a large part of the system because every low-level
      component is used by many higher-level services.
   ●​ Safety-critical systems with frequent updates. SOA is hard to test comprehensively.
      Either all the components must be certified with a strict standard and an exhaustive
      test suite or any single component update requires re-testing the entire system.


   Relations
   Service-Oriented Architecture:
   ●​ Is a stack of Layers each of which is divided into Services.
   ●​ Is often extended with an Enterprise Service Bus (a kind of orchestrating Middleware)
      and one or more Shared Databases.


   Examples
    This architecture was hyped at the time when enterprises were expanding by acquiring
smaller companies and conjoining their IT systems. The resulting merged systems were still
heterogeneous and the development experience unpleasant, which inclined popular opinion
towards the then novel notion of Microservices. As nearly everybody has turned from
merging existing systems to failing to apply Microservices in practice, the chance to find a
pure greenfield SOA project in the wild is quite low. Known examples of this topology
include:
    ●​ Distributed Monolith with synchronous interactions.
    ●​ Enterprise SOA that features a notorious Enterprise Service Bus.
    ●​ Domain-Oriented Microservice Architecture built of Cells.
    ●​ Automotive SOA which may actually be a Microkernel.
    ●​ SOA-topology Nanoservices.
   Distributed Monolith




     If a Monolith gets too complex and resource-hungry, the most simple & stupid way out of
the trouble is to deploy each of its component modules to a separate, dedicated hardware.
The resulting services still communicate synchronously and are subject to domino effect on
failure. Such an architecture may be seen as a (hopefully) intermediate topology in transition
to more independent and stable event-driven Services (or Cells).


   Enterprise SOA




    Multiple systems of Services, each featuring an API Gateway and sometimes a Shared
Database, are integrated, resulting in new cross-connections. Much of the orchestration logic
is removed from the API Gateways and reimplemented in an orchestrating Middleware
called Enterprise Service Bus (ESB). This option allows for fast and only moderately
intrusive integration (as no changes to the services, which implement the mass of the
domain logic, are required), but the single orchestrating component (ESB) often becomes
the bottleneck for future development of the system due to its size and complexity. It is likely
that if the orchestration were encapsulated in the individual API Gateways, the system would
be easier to deal with (making what is now marketed by WSO2 as Cell-Based Architecture).
   The layers of SOA are:
   ●​ Business Process (Task) – the definitions of use cases for a single business
      department, similar to the API Gateways layer of BFF.
   ●​ Services (Enterprise, Entity) – the implementation of the business logic of a
      subdomain, to be used by the tasks.
   ●​ Components (Application & Infrastructure, Utility) – external libraries and in-house
      utilities that are designed for shared use by the services layer.


   Domain-Oriented Microservice Architecture (DOMA)




    A huge business may build a SOA of Cells (called Domains) instead of plain Services.
That greatly simplifies:
    ●​ administration (by reducing the number of components at the system level – Uber
        packed 2200 Microservices into 70 Domains),
    ●​ refactoring of individual subsystems (which are isolated behind Cell Gateways),
    ●​ development of business logic (as programmers need to learn much fewer interfaces
        of components they rely on).
    Uber’s DOMA also makes heavy use of Ambassador Plugins which programmers from a
client service team develop for the services which they rely on. That allows for cross-Domain
customization (injection of business logic from another Cell) of a service’s behavior without
making slow and possibly failing interservice calls.
   (misapplied) Automotive SOA




    Automotive architectures were inspired by SOA, but the old AUTOSAR Classic looks
more like Microkernel (which indeed is similar to a 2-layered SOA with an ESB) while the
newer system diagrams resemble a Hierarchy. Therefore, they are addressed in the
corresponding chapters.


   Nanoservices
    It seems that some proponents of Nanoservices take them for a novel version of SOA –
with the old good promise of reusable components. However, as that promise was failing
miserably ever since the ancient days of OOP, it is of no surprise that in practice
Nanoservices are used instead to build Pipelines with little to no reuse.


   Evolutions
   SOA suffers from excessive reuse and fragmentation. To fix that, first and foremost, each
service of the components (utility) layer should be duplicated:
   ●​ Into every service that uses it, giving the developers who write the business logic full
       control over all the code which they use. Now they have several projects to support
       on their own (instead of asking other teams to make changes to their components).
   ●​ Or into Sidecars if you employ a Service Mesh, resulting in much fewer network hops
      (thus lower latency) in request processing, but retaining the inter-team dependencies.




   That removes the largest and most obvious part of the fragmentation, making the ESB (if
you use one) orchestrate only the entity layer.

   Afterwards you may deal with the remaining orchestration. The idea is to move the
orchestration logic from the ESB to an explicit layer of Orchestrators:
   ●​ Either a monolithic Orchestrator over all the services.
   ●​ Or Backends for Frontends with an Orchestrator per client type (department of an
       enterprise) if each client uses most of the services.
   ●​ Or go for Cells with an Orchestrator per subdomain if your clients are
       subdomain-bound.
   ●​ Or a combination of the above.




    Still another step is unbundling the Middleware, which supports multiple protocols via
Adapters:
    ●​ If you have a Service Mesh, the Adapters may be added to Sidecars.
    ●​ Otherwise there is an option of a hierarchical Middleware (Bus of Buses) if closely
         interacting components share protocols.
    Still, these evolutions of Middleware may not bring any real benefit except for removing
the ESB altogether, which may not be that bad after all when it is not misused.

    In any case, many of the evolutions will likely be very expensive, thus it makes sense to
conduct some of them gradually via a kind of strangler fig approach. Or let the architecture
live and die as it is.
   Summary
    Service-Oriented Architecture divides each of the integration, domain, and utility layers
into shared services. The extensive fragmentation and reuse degrade performance and
speed of development. Nevertheless, huge projects are known to survive with this
architecture.
   Hierarchy




    Command and conquer. Build a tree of responsibilities.
    Structure: A tree of components.
    Type: System topology or extension component.
                    Benefits                                   Drawbacks
Very good in decoupling logic               Global use cases may be hard to debug
Supports multiple development teams and     Poor latency for global use cases
technologies
Components may vary in their qualities      Operational complexity
Low-level components are easy to replace    Slow start of the project
Limited fault tolerance
    References: None good I know of.

    Though not applicable to every domain, hierarchical decomposition is arguably the best
way to distribute responsibilities between components. It limits the connections (thus the
number of interfaces and contracts for the team to keep in mind) of each component to its
parent and a few children, allowing for the building of complex (and even complicated)
systems in a simple way. The hierarchical structure is very flexible as it features multiple
layers of indirection (and often polymorphism), which makes addition, replacement, or
stubbing/mocking of leaf components trivial. It is also quite fault-tolerant as individual
subtrees operate independently.
    This architecture is not ubiquitous because few domains are truly hierarchical. Its high
fragmentation results in increased latency and poor debugging experience. Moreover,
component interfaces must be designed beforehand and are hard to change.
   Performance
    No kind of distributed hierarchy is latency-friendly as many use cases involve several
network hops. The fewer layers of the hierarchy are involved in a task, the better its
performance.




   Maintaining high throughput usually requires deployment of multiple instances of the root
component, which is not possible if it is stateful (as in control systems) and the state cannot
be split into Shards. The following tricks may help unloading the root:
   ●​ Aggregation (first met in Layers): a node of a hierarchy collects reports from its
        children, aggregates them into a single package, and sends the aggregated data up
        to its parent. This greatly reduces traffic to the root in large IIoT networks.
   ●​ Delegation (resembles strategy injection and batching for Layers): a node should try
        to handle all the low-level details of communication with its children without
        consulting its parent node. For a control system that means that its mid-level nodes
        should implement control loops for the majority of incoming events. For a
        computational system that means that its mid-level nodes should expose
        coarse-grained interfaces to their parent(s) while translating each API method call
        into multiple calls to their child nodes.
   ●​ Direct communication channels (previously described for Orchestrator): if the
        low-level nodes need to exchange data, their communication should not always go
        through the higher-level nodes. Instead, they may negotiate a direct link (open a
        socket) that bypasses the root of the hierarchy.
   Dependencies
    A parent node would usually define one (for polymorphic children) or more (otherwise)
SPIs for its child nodes to implement. The interfaces reside on the parent side because
low-level nodes tend to be less stable (new types of them are often added and old ones
replaced) therefore we don’t want our main business logic to depend on them.




   Applicability
   Hierarchy fits with:
   ●​ Large and huge projects. The natural division by both level of abstractness and
      subdomain allows for using smaller modules, ideally with intuitive interfaces. The
      APIs for each team to learn are limited to just a few which their component interacts
      with directly.
   ●​ Systems of hardware devices. Real-world IIoT systems may use a hierarchy of
      controllers to benefit from autonomous decision-making and data aggregation.
   ●​ Customization. The tree-like structure provides opportunities for easy customization.
      A medium-sized hierarchical system may integrate hundreds of leaf types.
   ●​ Survivability. A distributed hierarchy retains limited functionality even if several of its
      nodes fail.

   Hierarchy fails with:
   ●​ Cohesive domains. Horizontal interactions between nodes that belong to the same
      layer bloat interfaces as they have to pass through parent nodes.
   ●​ Quick start. Finding (and verifying) a good hierarchical domain model may be hard if
      at all possible. Debugging an initial implementation will not be easy.
   ●​ Low latency. System-wide scenarios involve many cross-component interactions
      which are slow in distributed systems.
   Relations




   Hierarchy:
   ●​ Can be applied to Orchestrator, Middleware or Services.


   Variants by structure (may vary per node)
   Hierarchy comes in various shapes as it is more of a design approach than a
ready-to-use pattern:


   Polymorphic children
    All the child nodes managed by a given parent node expose the same interface and
contract. This tends to simplify the implementation of the parent and resembles the
inheritance of OOD.
    Example: a fire alarm system may treat all of its fire sensors as identical devices, even
though the real hardware comes from many manufacturers.


   Functionally distinct children
   The managing node is aware of several kinds of children that vary in their APIs and
contracts, just like with the composition in OOD.
   Example: an intrusion alarm logic may need to discern between cat-affected IR sensors
and mostly cat-proof glass break detectors.


   Variants by direction
    A Hierarchy may have its root at the top (client side), at the bottom (deep infrastructure),
or no root at all (recursive decomposition):
   Top-Down Hierarchy: Orchestrator of Orchestrators,
Presentation-Abstraction-Control (PAC), Hierarchical
Model-View-Controller (HMVC)




    In the most common case Hierarchy is applied to business logic to build a layered
system which grows from a single generic high-level root into a swarm of specialized
low-level pieces. The most obvious applications are protocol parsers, decision trees, IIoT
(e.g. a fire alarm system of a building), and modern automotive networks. A marketplace that
allows for customized search and marketing algorithms within each category of its goods
may also be powered by a hierarchy of category-specific services.
    Presentation-Abstraction-Control (PAC) [POSA1, POSA4] applies Top-Down Hierarchy to
a user-facing application, providing each of the resulting layered nodes with its own widget
(presentation) on the UI screen (which is the presentation of the root node). Controls are
responsible for inter-node communication and integration logic, while domain logic and data
reside in abstractions.
    Hierarchical Model-View-Controller (HMVC) is similar, but its views access models
directly, like in MVC, and every model synchronizes with the global data. This pattern was
used in rich clients.
   Bottom-Up Hierarchy: Bus of Buses, Network of Networks,
Hierarchical Middleware




   Other cases require building a common base for intercommunication between several
networks which vary in their protocols (and often their hardware). The root of such a
Hierarchy is a Middleware generic and powerful enough to cover the needs of all the
specialized networks which it interconnects.
   Example: Automotive networks, integration of corporate networks, the Internet.


   In-Depth Hierarchy: Cell-Based (Microservice) Architecture (WSO2
version), Segmented Microservice Architecture, Services of Services,
Clusters of Services




    When several services in a system grow large, in some cases it is possible to divide
each of them into subservices. Each group of the resulting subservices (known as a Cell,
Domain or Cluster [DEDS]) usually implements a bounded context [DDD]. It is hidden behind
its own Cell Gateway and may even use its own Middleware. Subservices of a Cell may
share a database and may be deployed as a single unit. This keeps the system’s integration
complexity (the length of its APIs and the number of deployable units) reasonable while still
scaling development among many teams or individuals, each owning a service. If each
instance of a Cell owns a shard of its database, the system becomes more stable as there is
no single point of failure (except for the Load Balancer called Cell Router). Another benefit is
that Cells can be deployed to regional data centers to improve locality for users of the
system. However, that will likely cause data synchronization traffic between the data centers.
    The Cell-Based Architecture (Segmented Microservice Architecture) may be seen as a
combination of an Orchestrator of Orchestrators and a Bus of Buses where the subservices
are leaf nodes of both hierarchies while the API Gateways of the Cells are their internal
nodes.
    Uber compacted 2200 Microservices into 70 Cells arranged in a SOA-style topology
called Domain-Oriented Microservice Architecture.


   Evolutions
   ●​ The upper component of a Top-Down Hierarchy can be split into Backends for
      Frontends.




   Summary
   Hierarchy fits a project of any size as it evenly distributes complexity among the system’s
many components. However, it is not without drawbacks in performance, debuggability, and
operational complexity. Moreover, very few domains allow for seamless application of this
architecture.
    Part 5. Implementation metapatterns
   A few architectures focus on implementation of components:


   Plugins




   The Plugins family of patterns is about separating a system’s main logic from the
customizable details of its behavior. That allows for the same codebase to be used for
multiple flavors or customers.
   Includes: Plug-In Architecture, Addons, Strategy, Hooks.


   Hexagonal Architecture




     Hexagonal Architecture is a specialization of Plugins where every external dependency
is isolated behind an Adapter, making it easy to update or replace third-party components.
   Includes: Ports and Adapters, Onion Architecture, and Clean Architecture;
Model-View-Presenter (MVP), Model-View-ViewModel (MVVM), Model-View-Controller
(MVC), and Action-Domain-Responder (ADR); Pedestal and Cell (Cluster or Domain).


   Microkernel




    Microkernel is another derivation of Plugins, featuring a rudimentary core component
which mediates between resource consumers (applications) and resource providers. The
microkernel is a Middleware to the applications and an Orchestrator to the providers.
    Includes: operating system, software framework, virtualizer, distributed runtime,
interpreter, configuration file, Saga Engine, and AUTOSAR Classic Platform.


   Mesh




   A Mesh consists of intercommunicating shards, each of which may host an application.
The shards coalesce into a fault-tolerant distributed Middleware.
   Includes: peer-to-peer networks, Leaf-Spine Architecture, Actors, Service Mesh, and
Space-Based Architecture.
   Plugins




     Overspecialize, and you breed in weakness. Customize the system through attachable
modules.
     Known as: Plug-In Architecture [FSA], Extension Architecture, (misapplied) Microkernel
(Architecture) [POSA1, POSA4, SAP, FSA], Plugin [PEAA], Strategy [GoF, POSA4],
Reflection [POSA1, POSA4], Aspects, Hooks.
     Structure: A Monolith or subsystem extended with one or more modules that customize
its behavior.
     Type: Implementation, extension components.
                    Benefits                                      Drawbacks
Some aspects are easy to customize             Testability is poor (too many combinations)
The customized system is relatively            Performance is suboptimal
light-weight
Platform-specific optimizations are supported Designing good SPIs for plugins is hard
The custom pieces may be written in a
different programming language or DSL
     References: [SAP] and [FSA] mistakenly call this pattern Microkernel and dedicate
chapters to it.

    Most systems require some extent of customizability that may range from the basic
codec selection by a video player to the screens full of tools and wizards unlocked once you
upgrade your subscription plan. This is achieved by keeping the core functionality separate
from its extensions, which are developed by either your team or external enthusiasts to
fine-tune the behavior of the system. The cost of flexibility is paid in complexity of design –
the need to predict which aspects should be customizable and which SPIs (Service Provider
Interfaces) are good for both known and still unknown uses by the extensions. If the
communication between the core and plugins is heavy, performance may suffer.
   Performance
    Using plugins usually degrades performance. The effect may be negligible for in-process
plugins (such as strategies or codecs) but it becomes noticeable if inter-process
communication or networking is involved.

    The only case for a plugin to improve performance of a system that I can think of is when
a part of the client’s business logic moves to a lower layer of a system or to another service
forming an Ambassador Plugin. That is similar to the strategy injection optimization for
Layers. Real-world examples include:
    ●​ The use of stored procedures in databases,
    ●​ HFT rules and price tables uploaded to a network card or FPGA,
    ●​ Customization of a supplier Cell for varying needs of its client Cells in
        Domain-Oriented Microservice Architecture.
   Dependencies
    Each plugin depends on the core’s API (for Addons) or SPI (for Plugins) for the
functionality it extends. That makes the APIs and SPIs nearly impossible to modify, only to
extend, as there tend to be many plugins in the field, some of them out of active
development, that rely on any given method of the already published interfaces.




   Applicability
   Plugins are good for:
   ●​ Product lines. The shared core functionality and some plugins are reused by many
      flavors of the product. Per-client customizations are largely built using existing
      plugins.
   ●​ Frameworks. A framework is a functional core to be customized by its users. When
      shipped with a set of plugins it becomes ready-to-use.
   ●​ Platform-specific customizations. Plugins allow both for native look and feel (e.g.
      desktop vs mobile vs console) and for the use of platform-specific hardware.

   Plugins do not perform well in:
   ●​ Highly optimized applications. Any generic code tends to be inefficient. A generic SPI
      that serves a family of plugins is unlikely to be optimized for the use by any one of
      them.
Relations




Plugins:
●​ Implement Monolith, Layers, or Cell.
●​ Extend Monolith, Layers, or Cell with one or two layers of services.


Variants
Plugins are omnipresent if we take Strategy [GoF] for a kind of plugin. They vary:


By the direction of communication
A plugin may:
●​ Provide input to the core (as UI screens and CLI connections do).
●​ Receive output from the core (e.g. collection of statistics).
●​ Participate in both input and output (like health check instrumentation).
●​ Take the role of Controller (Orchestrator) – the plugin processes events from the core
    and decides on the core’s further behavior.
●​ Be a data processor – the plugin implements a part of a data processing algorithm
    which is run by the core. This enables platform-specific optimizations, like SIMD or
    DSP.


By linkage
Plugins may be built in or selected dynamically:
●​ Every flavor (e.g. free, lite, pro, premium) of a product line incorporates a single set
   of plugins (configuration) built into the application. Web services often use this kind of
   customization for Multitenancy.
●​ Other systems choose and initiate their plugins on startup according to their
   configuration files or licenses.
●​ Still others support attaching and detaching plugins dynamically at runtime.
   By granularity
   Plugins come in different sizes:
   ●​ Small functions or classes are built into the core. They seem to implement the
      Strategy [GoF] / Plugins [PEAA] design patterns.
   ●​ Aspects, such as logging and memory management, pervade a system and are
      accessed from many places in its code. Reflection [POSA1, POSA4] probably
      belongs there.
   ●​ Modules are plugged in as separate system components. This kind of Plugins
      matches the topic of this book and is further developed by Hexagonal Architecture
      and Microkernel.


   By the number of instances
   A plugin may be:
   ●​ Mandatory (1 instance), like a piece of algorithm used by the core for a calculation.
   ●​ Optional (0 or 1 instance), like a smart coloring scheme for a text editor.
   ●​ Subscriptional (0 or more instances), like log output which may go to a console, the
       system log, a log file, socket, or to all of them simultaneously.


   By execution mode
   Plugins may be:
   ●​ Linked as a binary code called from within the core.
   ●​ Written in a domain-specific language (DSL) and interpreted by the core.
   ●​ Remote, available as a stand-alone web service or even hardware component which
      the core needs to access through a dedicated protocol.


   Examples
    Plugins can take different roles and places in the system. Though their classification and
naming has never been well established, we can discern the following kinds of plugins,
which are non-exclusive, meaning that a single application may support some or all of them
at once:
    ●​ A true Plugin provides custom low-level functionality.
    ●​ An Ambassador Plugin injects a part of a given service’s business logic into another
       service.
    ●​ An Extension modifies its target’s workflow (use cases).
    ●​ An Addin is a deeply integrated optional part of a system’s core logic.
    ●​ An Addon is an addition that wraps an application to improve user experience.
   True Plugin (or Plug-in)




    A true Plugin is registered with and called by the system’s core to provide (as an
algorithm) or extend (as a custom step) a specific low-level functionality. It is usually made
by a third party.
    Customizable software often exposes multiple interfaces for different kinds of Plugins,
some of which are optional (0 or 1 instance) or subscriptional (multiple instances) as
explained earlier.
    Examples: codecs in a video player, country-specific tax calculation rules in accounting
software, or filters in a traffic sniffer.


   Ambassador Plugin, Logic Extension




    A service may accept Plugins that act on behalf of peer services (are are their
Ambassadors) and are implemented by their teams. That inverts dependencies: whoever
wants to affect the behavior of your service uses your SPI to inject their code into your
service which apart from that remains self-contained. As a result, whatever used to be a
system-wide workflow becomes limited to a single subdomain.
    Though an Ambassador Plugin (aka Uber’s Logic Extension) may call the service on
whose behalf it acts, it is preferable performance-wise for it to make independent decisions
without cross-service calls (it works as a smart Cache that provides decisions instead of
data). For data-driven decisions the Ambassador may need to opaquely receive and store
data (Data Extension) in its host’s data store.
   Ambassador Plugins are widely used in Uber’s Domain-Oriented Microservice
Architecture to decouple its Cells.


   Extension




     An Extension changes use cases by modifying the application’s business logic, but it is
still called by the application’s core. An Extension may install a group of low-level Plugins
which add to the system’s low-level functionality whatever tools the Extension relies on.
     Examples: IDE customization.


   Addin (or Add-in)




   An Add-in is deeply integrated with the core – the system has been originally designed to
provide it thorough access to its internals. It comes from the system’s creators or external
teams that commit to the system core’s codebase.
   Examples: complex extensions for web browsers or static website generators.
   (inexact) Addon (or Add-on)




    Though any of the variants of Plugins described above may sometimes be called an
addon, there is a kind of system extension which perfectly matches the meaning of the word.
    A true Addon is built on top of the system’s API (not a dedicated SPI as with other kinds
of Plugins) and calls into the system from outside – it is a kind of an external Adapter or even
Orchestrator for the system.
    Examples: applications that provide user interface for command-line tools such as git.


   Summary
   Plugins allow for customization of a component’s behavior at the cost of increased
complexity, poor testability, and somewhat reduced performance.
   Hexagonal Architecture




    Trust no one. Protect your code from external dependencies.
    Known as: Hexagonal Architecture, or originally as Ports and Adapters.
    Structure: Monolithic or subdivided business logic extended with a set of (adapter,
component) pairs that encapsulate external dependencies.
    Type: Implementation.
                     Benefits                                   Drawbacks
Isolates business logic from external          Suboptimal performance
dependencies which thus become
expendable
The programmers of business logic don’t        The vendor-independent interfaces must be
need to learn any external technologies        designed before the start of development
Facilitates the use of stubs/mocks for testing
and development
Allows for qualities to vary between the
external components and the business logic
    References: Herberto Graça’s chronicles is the main overview of patterns in this chapter.
For Hexagonal Architecture there is the original article and a brief summary of its layered
variant in [LDDD]. Most of the Separated Presentation patterns are featured on Wikipedia
and there are collections of them from Martin Fowler, Anthony Ferrara, and Derek Greer.
Cells originate with WSO2 and Uber.

    Hexagonal Architecture (see the original article for the explanation of its name) is a
variation of Plugins that aims for self-sufficiency of a system’s business logic core. It hides
external components such as libraries, services, or data stores, which the business logic
would normally depend upon, behind adapters [GoF] that translate from the external
component’s interface to an interface (API or SPI) defined in terms of the business logic.
This indirection not only makes the bulk of the system’s code easy to port, test, and run in
isolation, but also allows for replacing external components and for changing the interfaces
or even the internal structure of the business logic late in the project’s life cycle.
    Though various kinds of Hexagonal Architecture are de facto industry standards, they
are not without drawbacks: the extra layer of indirection requires careful planning with
insights into how the system will evolve and which kinds of external components will need to
be integrated or which platforms the system will need to run on. It also adds boilerplate code
and prevents aggressive performance optimization that would rely on peculiarities of the
currently integrated external component.


   Performance
    Hexagonal Architecture is a strange beast performance-wise. The generic interfaces
between the core and adapters stand in the way of whole-system optimization and may add
a context switch. Still, at the same time, each adapter concentrates all the vendor-specific
code for its external dependency, which makes the adapter a perfect single place for
aggressive optimization by an expert or consultant who is proficient with the adapted
third-party software but does not have time to learn the details of your business logic. Thus,
some opportunities for optimization are lost while others emerge.
    Occasionally, the system may benefit from direct communication between the adapters.
However, that requires several of them to be compatible or polymorphic, in which case your
Hexagonal Architecture may in fact be a kind of a shallow Hierarchy. Examples include a
service which uses several databases which are kept in sync through Change Data Capture
(CDC) or a telephony gateway that interconnects various kinds of voice devices.
   Dependencies
   Each adapter breaks the dependency between the core that contains business logic and
an adapted component. This makes all the system’s components mutually independent –
and easily interchangeable and evolvable – except for the adapters themselves, which are
small enough to be rewritten as need arises.




   Still, there is a hidden pitfall of designing a leaky abstraction – an interface that looks
generic but whose contract matches that of the component it encapsulates, making it much
harder than expected to change the external component’s vendor.


   Applicability
   Hexagonal Architecture benefits:
   ●​ Medium-sized or larger components. The programmers don’t need to learn details of
      external technologies and may concentrate on the business logic instead. The code
      of the core becomes smaller as all the details of managing the external components
      are moved into their adapters.
   ●​ Cross-platform development. The core is naturally cross-platform as it does not
      depend on any (platform-specific) libraries or frameworks.
   ●​ Long-lived products. Technologies come and go, your product remains. Always be
      ready to change the technologies it uses.
   ●​ Unfamiliar domain. You don’t know how much load you’ll need your database to
      support. You don’t know if the library which you have selected is stable enough for
      your needs. Be prepared to replace vendors even after the public release of your
      product.
   ●​ Automated testing. Stubs and mocks are great for reducing load on test servers. And
      stubs for the SPIs which you wrote yourself are as easy as a pie.
   ●​ Zero bug tolerance. SPIs allow for event replay. If your business logic is deterministic,
      you can reproduce your user’s bugs in your office.
   Hexagonal Architecture is not good for:
   ●​ Small components. If there is little business logic, there is not much to protect, while
      the overhead of defining SPIs and writing adapters for them is high compared to the
      total development time.
   ●​ Write-and-forget projects. You don’t want to waste your time on long-term
      survivability of your code.
   ●​ Quick start. You need to show the results right now. No time for good architecture.
   ●​ Low latency. The adapters slow down communication. This is somewhat alleviated
      by creating direct communication channels between the adapters to bypass the core.


   Relations




   Hexagonal Architecture:
   ●​ Is a kind of Plugins.
   ●​ May be a shallow Hierarchy.
   ●​ Implements Monolith or Layers.
   ●​ Extends Monolith, Layers, or Services with one or two layers of Adapters.
   ●​ The MVC family of patterns is also derived from Pipeline.


   Variants by placement of adapters
    There is a variation in a distributed or asynchronous Hexagonal Architecture regarding
the deployment of adapters, which may reside with the components they adapt or stay
adjacent to the core:
   Adapters on the external component side




   If your team owns the component adapted, the adapter may be placed next to it. That
usually makes sense because a single domain message (designed in the terms of your
business logic) tends to unroll into a series of calls to an external component. The fewer
messages you send, the faster your system is.


   Adapters on the core side




    Sometimes you need to adapt an external service which you don’t control. In that case
the only real option is to place its adapter together with your core logic. For a monolithic core
(Ports and Adapters) the adapters may run in the core’s process as ordinary modules. A
distributed core (Cell) requires the adapters to be stand-alone components, which however
can be co-located and co-deployed with the core as Sidecars.
    Variants by encapsulation
    In most cases a component or subsystem is involved in two kinds of communication:
    ●​ Input/output from clients, users, or network devices which we draw on the upper side
        of diagrams. These events initiate the application’s use cases thus they are called
        primary or driving.
    ●​ The activities and calls initiated by the component itself while executing a use case.
        They usually target the infrastructure or external services, are called secondary or
        driven, and are drawn on the lower side.




Client output adapters, such as the view in MVC or responder in ADR, are treated as primary even though they are
called by the business logic. The reason is that such an adapter is a part of the client feedback loop which drives
the system’s behavior.

   We can protect a component from its environment by inserting adapters into its primary,
secondary, or both communication pathways:
    Upper half: Separated Presentation, Open Host Service




   Isolation on the input (primary, driving) side is achieved by designing an Application
Programming Interface (API) that provides access to your component’s use cases which
your software exists to implement and writing adapters that translate your API into
something convenient for every kind of communication used by your clients. For example,
you may need a desktop GUI, mobile GUI, CLI, web application (REST), and customer
(JSON or gRPC) adapters all of which are built on top of your component’s API.
   Input side isolation allows for your system to be used in different environments and roles
and enables automated testing of its business logic without hard-to-support GUI tests.

Though it may seem that a system’s business logic cannot depend on its interface (GUI or web API) because it is
the interface that calls the business logic, in fact the business logic must prepare the data it returns in the
format declared by the interface (for a web protocol) or output the data queried to a widget (for a GUI). Therefore,
making the business logic independent requires an Adapter to translate between the domain terms native to the
business logic and the data format used by a web protocol or GUI framework which calls the business logic.

   Separated Presentation protects business logic (model) from a dependency on the
Presentation Layer [DDD] (interactions with the system’s user via a window, command line,
or web page). There is a great variety of such patterns, commonly known as
Model-View-Controller (MVC) alternatives, which make three structurally distinct groups:
   ●​ Bidirectional flow – the view (user-facing component) both receives input and
      produces output, and there is often an extra adapter between it and the main system,
      resulting in Layers. These patterns make the Model-View-Presenter (MVP) family.
   ●​ Unidirectional flow – the controller receives input while the view only produces
      output, forming a kind of Pipeline. Such patterns are associated with
      Model-View-Controller (MVC).
   ●​ Hierarchical patterns with multiple models, discussed in the Hierarchy chapter.

    Open Host Service [DDD] is an enterprise pattern about providing functionality for use by
other components (hence the name) through publishing a stable interface, known as a
Published Language [DDD]. As the subject service should be able to change, and as its
clients may differ in their needs, requiring multiple Published Languages, an Open Host
Service usually involves an adapter for every Published Language it provides – just like
Separated Presentation does for supported UIs.
As is common with patterns, there is a slight difference between what the client-facing side comprises in
Separated Presentation and Open Host Service, with the last pattern including adapters for Publish-Subscribe
interfaces. Neither of these two patterns provides indirection for input streams of data or events.

    Lower half: Pedestal, Abstraction Layer, Anticorruption Layer




     In many cases you need to protect your component from its dependencies. If the bulk of
your code depends on a certain external service provider or component, you face a major
risk, called vendor lock-in, of that provider going out of business, being acquired and killed
by a larger company, or greatly increasing the price of its services. Therefore you better
define a Service Provider Interface (SPI) in terms of your business logic and write an adapter
between it and the external provider’s API. This way you will be able to change the external
provider by merely rewriting the adapter. It will also be easy to upgrade to new versions of
the provider’s API. The set of adapters to the services used by a component is called
Anticorruption Layer [DDD] because it protects the component from any external changes.
     There is a similar situation in embedded and systems programming where software
faces hardware. A hardware component is normally in production only for a few years before
being replaced by a newer, and often incompatible, chip. You have to make sure that your
business logic can run on any hardware that provides the functions it needs – therefore you
write hardware-specific drivers which adapt the target hardware’s interface to the
expectations of your business logic. The drivers make an Hardware Abstraction Layer while
the entire architecture is called a Pedestal.
     Another common case is platform independence – you may need to run your code under
different operating systems or cloud orchestrators, which requires an OS Abstraction Layer
(OSAL) or a Platform Abstraction Layer (PAL). And you may even use a Database
Abstraction Layer (DAL) to feel more secure.

Embedded software and operating systems don’t run use cases – they react to events which come from hardware.
This fact breaks the Hexagonal Architecture’s model of driving and driven adapters – any hardware component
can drive a part of the system’s behavior but none of them initiates use cases.

    The extra benefit of the isolation from infrastructure and external services by using
secondary or driven adapters is the ability to run against test doubles – local stubs or mocks
that replace an external dependency, saving testing time and money. They also allow for
implementing business logic before the external services which it will use are chosen, and
even replacing a service provider late in the project’s life cycle.
Stubs and mocks are test doubles – simplistic replacements for real-world components. They are used to run the
business logic in isolation – without the need to deploy any heavyweight libraries or services which the logic may
depend upon. A stub supports a single usage scenario in a single test case while a mock is more generic – its
behavior is programmed on a per test basis.

    Full encapsulation: Ports and Adapters




    Complete isolation of business logic – when both driving and driven communication is
mediated by adapters – not only reaps the benefits of both approaches described above but
also simplifies the main codebase because the entire business logic is written in its own
terms, called ubiquitous language [DDD]. It also lowers the cognitive complexity which its
programmers face because they don’t need to learn any external technology, and allows for
event replay to reproduce bugs (any reproducible bug is a dead bug) if the business logic is
deterministic.
    The pattern for full isolation of business logic is known as Ports and Adapters which is
the original Hexagonal Architecture.


    Examples
    Several patterns apply the principles of Hexagonal Architecture to different extents:
    ●​ The patterns of the MVP family add one or two layers of indirection between a GUI or
       web framework and the business logic.
    ●​ Those of the MVC family use separate adapters for input and output flows.
    ●​ Pedestal wraps each hardware component with a driver.
    ●​ Ports and Adapters fully isolate the system’s business logic from any dependencies.
    ●​ There are a few related architectures with layered cores.
    ●​ Cell isolates a group of services from the rest of the system.
  Model-View-Presenter (MVP), Model-View-Adapter (MVA),
Model-View-ViewModel (MVVM), Model 1 (MVC1), Document-View




    MVP-style patterns pass user input and output through one or more Presentation Layers.
Each pattern includes:
    ●​ View – the interface exposed to users. In Hexagonal Architecture’s terms it is an
        adapter for the OS GUI framework.
    ●​ An optional intermediate layer that translates between the view and model, beneficial
        for when the internal representation of the domain in the model diverges from the
        way it is presented to users by the view. It is this component which differentiates the
        patterns, both in name and function.
    ●​ Model – the whole system’s business logic and infrastructure, now independent from
        the method of presentation (CLI, UI, or web).
    Document-View [POSA1] and Model 1 (MVC1) skip the intermediate layer and connect
the view directly to the model (document). These are the simplest Separated Presentation
patterns for UI and web applications, respectively.
    In a Model-View-Presenter (MVP), the presenter (Supervising Controller) receives input
from the view, interprets it as a call to one of the model’s methods, retrieves the call’s
results, and shows them in the view, which is often completely dumb (Passive View). A
complex system may feature multiple view-presenter pairs, one per UI screen.
    A Model-View-Adapter (MVA) is quite similar to MVP, but it chooses the adapter on a per
session basis while reusing the view. For example, an unauthorized user, a normal user, and
an admin would access the model through different adapters which would show them only
the data and actions available under their permissions.
    A Model-View-ViewModel (MVVM) uses a stateful intermediary (ViewModel or
Presentation Model) which resembles a Response Cache, Materialized View, Reporting
Database, or the Read Model of CQRS – it stores all the data shown in the view in a form
which is convenient for the view to bind to. Changes in the view are propagated to the
ViewModel which translates them into requests to the underlying application (the true
model). Changes in the model (both independent and resulting from user actions) are
propagated to the ViewModel and, eventually, to the view.
   All those patterns exploit modern OS or GUI frameworks’ widgets which handle and
process mouse and keyboard input, thus removing the need for a separate (input) controller
(see below).




  Model-View-Controller (MVC), Action-Domain-Responder (ADR),
Resource-Method-Representation (RMR), Model 2 (MVC2), Game
Development Engine




   When your presentation’s input and output are of different natures (raw mouse
movement vs 3D graphics in UI, HTTP requests vs HTML pages in websites), it makes
sense to separate the Presentation Layer into dedicated components for input and output.
   Model-View-Controller (MVC) [POSA1, POSA4] allows for cross-platform development of
hand-crafted UI applications (which was necessary before universal UI frameworks
emerged) by abstracting the system’s model (its main logic and data, the core of Hexagonal
Architecture) from its user interface comprised of platform-specific controller (input) and view
(output):
    ●​ The controller translates raw input into calls to the business-centric model’s API. It
        may also hide or lock widgets in the view when required by the input or if the model’s
        state changes.
    ●​ The model is the bulk of UI-agnostic code which executes the controller’s requests
        and notifies the view and, optionally, controller when its data changes.
    ●​ Upon receiving a notification, the view reads, transforms, and presents to the user
        the subset of the model’s data which it covers.
    Each widget on the screen may have its own model-view pair. The absence of an
intermediate layer between the view and model makes the view heavyweight as it has to
translate the model's data format into something presentable to users – the flaw addressed
by the 3-layered MVP patterns discussed above.
    Both Action-Domain-Responder (ADR) and Resource-Method-Representation (RMR) are
web layer patterns. An action (method) receives a request, calls into a domain (resource) to
make changes and retrieve data, and brings the results to a responder (representation)
which prepares the return message or web page. ADR is technology-agnostic while RMR is
HTTP-centric.
    Model 2 (MVC2) is a similar pattern from the Java world with integration logic
implemented in the controller.
    A game development engine creates a higher-level abstraction over input from mouse /
keyboard / joystick and output to sound card and GPU while more powerful engines may
also model physics and character interactions. This role is quite similar to what the original
MVC did, with a couple of differences:
    ●​ Games often have to deal with the low-level and very chatty interfaces of hardware
        components, thus the input and output are at the bottom side of the system diagram.
    ●​ The framework itself makes a cohesive layer, becoming a kind of Microkernel.
    Another difference is that while MVC provides for changing target platforms by rewriting
its minor components (the view and controller), you are very unlikely to change your game
framework – instead, it is the framework itself that makes all the platforms look identical to
your code.
   Pedestal




    Pedestal is named after the shape of its diagram and describes a system that operates
multiple hardware components. On one hand, software takes years to write and stabilize. On
the other hand, there are many versions and even vendors for each kind of hardware
component, and they change over years. Therefore, the bulk of the software that contains
the system logic (called control) is decoupled from the hardware which it manages through
the use of hardware-specific drivers. As a result, changes in hardware require updates only
to the matching drivers, the business logic remaining intact.
    A similar pattern is in use with OS kernels, adjusted for the fact that the business logic
now resides in user applications, the kernel acting as an extra layer of indirection.
   Ports and Adapters, Hexagonal Architecture




    Ports and Adapters – the original Hexagonal Architecture – provides full isolation for its
business logic (core) by injecting adapters in all its communication pathways. As a result, the
core depends only on the interfaces, called ports (hence the name of the pattern), which it
defines, with the benefits discussed earlier in this chapter.
    Just like MVC it is based on, Ports and Adapters does not care about the contents or
structure of its core – it is all about isolating the core from its environment. The core may
have Layers or Modules, or even Plugins inside, but this pattern has nothing to say about
them.
   DDD-Style Hexagonal Architecture, Onion Architecture, Clean
Architecture




    As Hexagonal Architecture built upon the Domain-Driven Design’s (DDD) idea of
isolating business logic with Adapters (see the Anticorruption Layer and Open Host Service
patterns), it was quickly integrated back into DDD [LDDD]. However, as Ports and Adapters
appeared later than the original DDD book, namely [DDD], there is no universal agreement
on how this architecture should work:
    ●​ The cleanest way is for the domain layer to have nothing to do with the database –
        with this approach the application asks the repository (the database adapter) to
        create aggregates (domain objects), then executes its business actions on the
        aggregates, and tells the repository to save the changed aggregates back to the
        database.
    ●​ Others say that in practice the logic inside an aggregate may have to read additional
        information from the database or even depend on the results of persisting parts of the
        aggregate. Thus it is the aggregate, not the application, which should save its
        changes, and the logic of accessing the database leaks into the domain layer.
    ●​ Onion Architecture (see the original article for the meaning of the name) – one of
        early developments of Hexagonal Architecture and DDD – always splits the domain
        layer into a domain model and domain services. The domain model layer contains
        classes with business data and business logic, which are loaded and saved by the
        mostly stateless domain services layer just above it. And the upper application
        services layer drives use cases by calling into both domain services and the domain
        model.
    ●​ There is also Clean Architecture which seems to generalize the approaches above
        without delving into practical details – thus the way it saves its aggregates remains a
        mystery.
   Cell, Cluster, Domain




    A Cell (WSO2 name), Cluster [DEDS], or Domain (Uber’s name) is an encapsulated
cluster of services which implements a subdomain and is usually deployed as a single unit. It
is modeled after a living cell whose contents are isolated with a membrane. As a rule of
thumb [DEDS], the communication inside a Cell is synchronous, allowing for complex
orchestrated use cases that involve the tightly coupled Cell components. Contrariwise, Cells
are usually loosely coupled among themselves and the communications between them tend
to be asynchronous (choreography).

     A Cell may naturally emerge when a subdomain service becomes too large for
comfortable development, which usually means that at least its domain layer (already limited
to a single subdomain) is to be subdivided into sub-subdomain components. If other layers
remain intact, this leads to a Sandwich, otherwise the result is a subsystem of Services or a
Pipeline.
   Another way a Cell can arise is when architects have overcommitted themselves to
Microservices, gradually introducing hundreds of them and turning their project into a
Microservice Hell. Now they need to group their services to:
   ●​ Have a clear high-level picture of what is going on in the system.
   ●​ Cut accidental dependencies between their services and the teams behind them.
   ●​ Improve latency by co-locating the services that interact intensely.




   In the simplest implementation, the Cell’s contents are hidden from its clients by a Cell
Gateway which acts as an Open Host Service, allowing for anything inside the Cell to be
changed at will with no effect on the outside world.

In practice, there are three kinds of outgoing traffic: responses to incoming client requests, pub/sub notifications,
and requests to external services. In a Cell, the responses are sure to pass through or be generated by the Cell
Gateway. Indeed, a response usually reuses the request’s transport, therefore if a request arrives at the Gateway,
the corresponding response should also start there. Notifications are harder to pinpoint: on one hand, they are a
part of the Cell’s API which the Gateway takes care of. However, that means that the Cell’s internals must be
aware of the Gateway’s existence to use it for their notifications, thus creating a dependency that violates the
normal order for a layered system. Finally, outgoing requests bypass the Cell Gateway whose role is limited to the
Cell’s API.

    Better developed Cells employ Adapters for outgoing requests to build an Anticorruption
Layer that protects the Cell’s contents from changes in its environment. Please note that,
unlike in Ports and Adapters, there is no Adapter for the Cell’s database(s) as they are inside
the Cell’s perimeter.
    Another improvement, popularized by Uber’s Domains, is the use of Ambassador
Plugins which run pieces of business logic that belong to other Cells inside a host Cell. That
both avoids slow intercell calls and boosts the system’s fault tolerance as each Cell can now
operate independently.
In Uber, the service responsible for a driver’s status accepts Plugins from other services, such as safety checks or
compliance, which can block the driver from appearing in the system and responding to ride requests.

    Cells facilitate recursive decomposition by subdomain. They are the building blocks for
the following patterns:
    ●​ Cell-Based Architecture which is hierarchical Services.
    ●​ Domain-Oriented Microservice Architecture which is a SOA boosted by Ambassador
         Plugins.


    Summary
    Hexagonal Architecture isolates the component’s business logic from its external
dependencies by inserting adapters between them. It protects from vendor lock-in and
allows for late changes of third-party components but requires all the APIs and SPIs to be
designed before programming can start and often hinders performance optimizations.
   Microkernel




    Communism. Share resources among consumers.
    Known as: Microkernel (Architecture) [POSA1, POSA4 but not SAP and FSA].
    Structure: A layer of Orchestrators over a Middleware over a layer of Services.
    Type: System topology, implementation.
                    Benefits                                     Drawbacks
The system’s complexity is evenly distributed The API and SPIs are very hard to change
among the components
The resource providers are easy to replace Performance is suboptimal
The components can have independent            Latency is often unpredictable
qualities
A resource provider can be implemented and
tested in isolation
Each application is sandboxed by the
microkernel
The system is platform-independent
    References: the Microkernel pattern in [POSA1].

    While vanilla Plugins and Hexagonal Architecture keep the business logic in their
monolithic core components, Microkernel treats the core as a thin Middleware (called
microkernel) that connects user-facing applications (external services) to resource providers
(internal services). The resource in question can be anything ranging from CPU time or RAM
to business functions. The external services communicate with the microkernel through its
API while the internal services implement the microkernel's service provider interfaces (SPIs)
(usually there is one kind of internal service and an SPI per resource type).
    On one hand, the pattern is very specific and feels esoteric. On the other – it is
indispensable in many domains, with many more real-life occurrences than would be
expected. Microkernel finds its place where there are a variety of applications that need to
use multiple shared resources, with each resource being independent of others and
requiring complex management.


   Performance
    The microkernel, being an extra layer of indirection, degrades performance. The actual
extent varies from a few percent for OSes and virtualizers to an order of magnitude for
scripts. There is also a more grievous aspect of performance degradation, namely that
latency becomes unpredictable as soon as the system runs short of one of the shared
resources: memory, disk space, CPU time, or even storage for deleted objects. That is why
real-time systems rely on extremely minimalistic real-time OSes or even run on bare metal.
    It is common to see system components communicate directly via shared memory or
sockets bypassing the microkernel to alleviate the performance penalty which it introduces.


   Dependencies
    The applications depend on the API of the microkernel while the providers depend on its
SPIs. On one hand, that isolates the applications and providers from each other, letting them
develop independently. On the other hand, the microkernel’s API and SPIs should be very
stable to support older versions of the components which the microkernel integrates.




   Applicability
   Microkernel is applicable in:
   ●​ Systems programming. You manage system resources and services which will be
      used by untrusted client applications. Hide the real resources behind a trusted proxy
      layer. Be ready to change the hardware platform without affecting the existing client
      code.
   ●​ Frameworks that integrate several subdomains. The microkernel component
      coordinates multiple specialized libraries. Its API is a Facade [GoF] for the
      functionality which it organizes.
   ●​ Scripting or DSLs. The microkernel is an Interpreter [GoF] which lets your clients’
      code manage the underlying system.
Microkernel does not fit:
●​ Coupled domains. Any degree of coupling between the resource providers
   complicates the microkernel and its SPIs, and is likely to degrade performance,
   which, however, may be salvaged by introducing direct communication channels
   between the providers.


Relations




Microkernel:
●​ Is a specialization of Plugins.
●​ Is related to Backends for Frontends, which is a layer of Orchestrators over a layer of
   Services; Microkernel adds a Middleware in between.
●​ Is a kind of 2-layered SOA with an ESB.
●​ The microkernel layer serves as (implements) a Middleware for the upper (external)
   Services and often makes an Orchestrator for the lower (internal) Services.
●​ May be implemented by a Mesh.


Examples
Microkernel can appear in many forms:
●​ An Operating System shares hardware resources among many applications.
●​ A Software Framework provides a unified interface to access several libraries.
●​ A Virtualizer maintains a generic interface to run guest software on any host OS and
   hardware.
●​ An Interpreter executes client scripts in a sandbox.
●​ A Configurator sets up a system in accordance with a configuration file.
●​ A Saga Engine runs distributed transactions.
●​ An AUTOSAR Classic Platform provides automotive applications with access to any
   chip on board.
   Operating System




    The original inspiration for Microkernel, namely operating systems, provides an almost
perfect example of the pattern, even though their kernels are not that “micro-” (unless you
are running MINIX or QNX). Device drivers (internal services) encapsulate available
hardware resources (see Pedestal) and make them accessible to user-space applications
(external services) via an OS kernel. Drivers for a given kind of subsystem (e.g. network
adapter or disk drive) are polymorphic towards the kernel and match the hardware installed.


   Software Framework, Pluggable Component Framework




   In a Software Framework or Pluggable Component Framework [DDD] the microkernel
(abstract core [DDD]) is a Facade [GoF] that integrates a set of libraries and exposes a
user-friendly high-level interface. PAM looks like a reasonably good example.
   Virtualizer, Hypervisor, Container Orchestrator, Distributed Runtime




    Hypervisors (Xen), PaaS and FaaS, container orchestrators (Kubernetes) [DDS], and
distributed actor frameworks (Akka, Erlang/Elixir/OTP) use resources of the underlying
computer(s) to run guest applications. A hypervisor virtualizes the resources of a single
computer while a distributed runtime manages those of multiple servers – in the last case
there are several instances of the same kind of an internal server which abstracts a host
system.


   Interpreter, Script, Domain-Specific Language (DSL)




    User-provided scripts are run by an Interpreter [GoF] which also allows them to access a
set of installed libraries. The Interpreter is a microkernel, and the syntax of the script or DSL
which it interprets is the microkernel’s API.
   Configurator, Configuration File




   Configuration files may be regarded as short-lived scripts that configure the underlying
modules at the start of the system. The parser of the configuration file is a transient
microkernel.


   Saga Engine




   A Saga [MP] orchestrates distributed transactions. It may be written in a DSL which
requires a compiler or interpreter, which is a microkernel, to execute.
   AUTOSAR Classic Platform




    The notorious automotive standard, though inspired by SOA, is structured as a
distributed / virtualized Microkernel. The application layer comprises a network of software
components spread out over hundreds of chips which are, for some secret reason, called
electronic control units (ECUs). Both communication paths between the software
components and much of the system’s code are static (auto-generated at compilation time).
A software component may access hardware of its ECU via standard interfaces.
    The microkernel shows up as Virtual Functional Bus (VFB) which, as a distributed
Middleware, provides communication between the applications by virtualizing multiple
Runtime Environments (RTEs) – the local system interfaces.


   Summary
   Microkernel is a ubiquitous approach to sharing resources among consumers, where
both resource providers and consumers may be written by external companies.
   Mesh




   Hive mind. Go decentralized.
   Known as: Mesh, Grid.
   Structure: A system of interconnected Shards which usually make a Middleware.
   Type: Implementation.
                    Benefits                                   Drawbacks
No single point of failure                  Overhead in administration and security
The system is able to self-heal             Performance is likely to suffer
Great scalability                           The Mesh engine is very hard to debug
Available off the shelf                     Unreliable communication must be accounted
                                            for in the code
   References: Wikipedia and [DDIA] on topology and protocols. [FSA] on Service Mesh
and Space-Based Architecture. A long and short article on Service Mesh.

     If a system is required to survive faults, all of its components must be both sharded and
interconnected, which is the definition of a Mesh – a network of interacting instances
(nodes). In most cases the lower layer of a shard implements connectivity while the business
logic resides in its upper layer(s). Whilst the connectivity component tends to be identical in
every node of a system, the upper components may be identical – forming Shards, or
different – forming Services.
     Most Meshes support adding and removing parts of their networks dynamically, which
allows for scaling up, scaling down, and fault recovery. That is achieved through a flexible
network topology, which has the chance of missing or duplicating requests, which may lead
to a single action being executed by two instances of a service in parallel or by the same
instance twice. Moreover, Mesh-mediated communication is likely to be slower than direct
one.
   Performance
    In most (all?) implementations the user application is colocated with a node of the Mesh,
thus communicating through the Mesh does not add an extra network hop (which would
strongly degrade performance). However, that holds true only when the Mesh node knows
the destination of the message it should send – when it has already established a
communication channel towards it. Finding a new destination may not always be easy and
would often require consulting registries, and sometimes waiting for the network topology to
stabilize, which may involve timeouts (like the ones you could have experienced with
torrents). On the other hand, no other architecture is known to seamlessly support huge
networks.


   Dependencies
   Mesh, being a sharded Middleware, inherits dependencies from both of its parent
metapatterns:
   ●​ As with Middleware, the services that run over a Mesh depend both on the Mesh’s
      API and on each other (or on a shared message format, aka Stamp Coupling, or a
      Shared Repository if they use one for communication).
   ●​ As with Shards, the nodes of the Mesh should communicate through a backward-
      and forward-compatible protocol as there will likely be periods of time when multiple
      versions of the Mesh nodes coexist.


   Applicability
   Mesh is perfect for:
   ●​ Dynamic scaling. Instances of services may be quickly added or removed.
   ●​ High availability. A Mesh is very hard to disable or kill because it both creates new
      instances of failed services and finds routes around failed connections.

   Mesh fails in:
   ●​ Low latency domains. Spreading information through a Mesh is slow and sometimes
      unreliable.
   ●​ Security-critical systems. A public Mesh exposes a high attack surface while the
      scalability of private deployments is limited by the installed hardware.
   ●​ Quick and dirty programming. The possible message duplication may cause evil
      bugs if you ignore the risks.


   Relations
   Mesh:
   ●​ Misuses Shards.
   ●​ Uses Layers.
   ●​ Is the base for running multiple instances of a Monolith, layers, or services.
   ●​ Implements a distributed Middleware, Shared Repository, or Microkernel.


   Variants
   Meshes are known to vary:
By structure
The connections in a Mesh can be:
●​ Structured or pre-defined – the Mesh is pre-designed and hard-wired. This kind of
   topology provides redundancy but not scalability.
●​ Unstructured or ad-hoc – nodes can be added or removed at runtime, restructuring
   the Mesh.


By connectivity
Each node is:
●​ Connected to all other nodes – a fully connected Mesh. Such Meshes are limited in
   size because the number of interconnections grows as a square of the number of
   nodes. Notwithstanding, they offer the best communication speed and delivery
   guarantees.
●​ Connected to some other nodes. There are many possible topologies with the choice
   for any given task better left to experts.


By the number of mesh layers
The connected nodes of a Mesh may be:
●​ Identical (one-layer Mesh). A node behaves according to its site in the network.
●​ Specialized (multi-layer Mesh). Some nodes implement trunk (route messages and
   control the topology) while others are leaves (run user applications).


Examples
The diversity of Meshes can be seen in the following examples:
●​ Peer-to-Peer Networks for sharing files, CPU time, or Internet access.
●​ Leaf-Spine Architecture found in datacenters.
●​ Actors – class-like software entities that communicate through messaging.
●​ Service Mesh which hosts Microservices.
●​ Space-Based Architecture which co-locates service instances and nodes of a
   distributed in-memory data store.
   Peer-to-Peer Networks




    Peer to Peer (P2P) networks are intended for massive resource sharing over unstable
connections. The resource in question may be data (torrents, blockchain, P2PTV), CPU time
(volunteer computing, distributed compilation), or Internet access (Tor, I2P). In most cases it
is shared over an unstructured (as participants join and leave) 2-layer (there are dedicated
servers that register and coordinate users) network which is overlaid on top of the Internet.
All the leaf nodes run identical narrowly specialized software (i.e. either file sharing or
blockchain, but not both at once) which provides the clients with access to resources of other
nodes, making a kind of distributed Middleware or Shared Repository.
    Examples: torrent, onion routing (Tor), blockchain.


   Leaf-Spine Architecture, Spine-Leaf Architecture




   This datacenter network architecture is a rare example of a structured fully connected
Mesh. It consists of client-facing (leaf) and internal (spine) network switches. Each leaf is
connected to every spine, allowing for very high bandwidth (by distributing the traffic over
multiple routes) that is almost insensitive to failures of individual hardware as there are
always many parallel connections.


   Actors




   A system of Actors may be classified as a fully connected Mesh with the actors’ message
queues being the nodes of the Mesh. Any actor can post messages to the queue of any
other actor which it knows about, as all the actors share a virtual namespace or physical
address space.


   Service Mesh




    A Service Mesh [FSA, MP] is a distributed Middleware for running Microservices. It is a
2-layer Mesh which contains one or a few management nodes (control plane) and many
user nodes (data plane). Each data plane node colocates:
    ●​ A mesh engine node that deals with connectivity,
     ●​ One or more Sidecars (Proxies where the support of cross-cutting concerns – the
         identical code in use by every service, e.g. logging or encryption – resides),
     ●​ A user application (microservice) that differs from node to node.
     The control plane (re-)starts, updates, scales, and collects statistics from the nodes of
the data plane.
     Service Mesh addresses some of the weaknesses of naive Services: it provides tools for
centralized management and allows for virtual sharing (through creating physical copies) of
libraries to be accessed by all the service instances. It also takes care of scaling and load
balancing.
     Ready-to-use Service Mesh frameworks are popular with the Microservices architecture.


   Space-Based Architecture




   Space-Based Architecture [SAP, FSA] is a kind of Service Mesh with an integrated
Shared Repository (a tuple space – shared dictionary – called Data Grid) and an
Orchestrator (called Processing Grid). The user services are called Processing Units. They
may be identical (making Shards) or different (resulting in Services). This architecture is
used for:
   ●​ Highly scalable systems with relatively small datasets, in which case the entire
        database contents are replicated in the memory of each node. This works around the
        throughput and latency limits of an ordinary database.
   ●​ Huge datasets, with each node owning a part of the total data. This hacks around the
        storage capacity and latency limits of a database, which may even be kept out of the
        loop, leaving the Mesh as the only data storage.
   There are multiple instances of the same data in Processing Units. Any change to the
data in one unit must propagate to other units. That can be done in several ways:
     ●​ Asynchronously, causing conflicts if the same data is changed elsewhere at the same
         time.
     ●​ Synchronously, waiting for the propagation results and conflict resolution – a kind of
         distributed transaction which has poor latency.
     ●​ The unit takes write ownership of the data before the write. That is not good for
         latency as well, but it may be a good choice for an evenly distributed load if the Mesh
         engine provides temporary locality of requests, i.e. it forwards requests that touch the
         same data to the same node.
     The choice of the strategy depends on your domain.
     The in-memory data in the nodes is usually loaded from a Persistent Database on
initialization of the system, and any change to the data is replicated asynchronously back to
the Persistent Database, which serves as a means of fault recovery in the unlikely case the
entire Mesh goes down.


   Summary
    Mesh is a layer of intercommunicating instances of an infrastructure component that
makes a foundation for running custom services in a distributed environment. This
architecture is famous for its scalability and fault tolerance but is too complex to implement
in-house, and may incur performance, administration and development overhead.
                              Part 6. Analytics
    This part is dedicated to analyzing the architectural metapatterns, for if this book’s
taxonomy of patterns is a step forward from the state of the art, it should bear fruits for us to
pick.

    I had no time to research every idea collected while the book was being written and its
individual chapters published for feedback. A few of those pending topics, which may make
additional chapters in the future, are listed below:
    ●​ Some architectural patterns (CQRS, Cache, Microservices, etc.) appear under
        multiple metapatterns. Each individual case makes a story of its own, teaching about
        both the needs of software systems and uses of metapatterns.
    ●​ There are different ways to split a component into subcomponents: Layers of
        Services differ from Layered Services. This should be investigated.
    ●​ An architectural quality may depend on the structure of the system. For example, a
        client request may be split into three subrequests to be processed sequentially or in
        parallel, depending on the topology (e.g. Pipeline, Orchestrated Services or
        Replicas), thus it is topology which defines latency. We can even draw formulas like:
            ○​ L = L1 + L2 + L3 for Pipeline,
            ○​ L = MAX(L1, L2, L3) for Orchestrated Services which run in parallel,
            ○​ L = MIN(L1, L2, L3) for Replicas with Request Hedging.

   Other smaller topics that I was able to look into made the following chapters:
   ●​ Comparison of the ways different architectures share functionality or data, build
      pipelines, and use dependency inversion and indirection.
   ●​ Ambiguous patterns whose meaning differs from author to author.
   ●​ Evolution of the software architecture during a product’s life cycle.
   ●​ Real-world examples that inspire metapatterns.
   ●​ Cohesion and decoupling as the main architectural drivers: their influence on forces,
      interplay in patterns and, finally, a short guide on choosing an architecture suitable
      for your project.
   Comparison of architectural patterns
   This chapter is a compilation of small sections, each of which examines one aspect of
the architectural patterns included in this book. It shows the value of having the list of
metapatterns to iterate over and analyze.


   Sharing functionality or data among services
    Architectural patterns manifest several ways of sharing functionality or data among their
components. Let’s consider a basic example: calls to two pieces of business logic need to be
logged, while the logger is doing something more complex than mere console prints.
Additionally, the business logic also needs to access a system-wide counter.


   Direct call
    The simplest way to use a shared functionality (an aspect) is to call the module which
implements it directly. This is possible if the users and the provider of the aspect reside in
the same process, as in a Monolith or module-based (single application) Layers.
    Sharing data inside a process is similar, but usually requires some kind of protection,
such as an RW lock, around it to serialize access from multiple threads.




   Make a dedicated service
     In a distributed system you can place the functionality or data to share into a separate
service to be accessed over the network, yielding Service-Oriented Architecture for shared
utilities or a Shared Repository / Polyglot Persistence for shared data.
   Delegate the aspect
    A less obvious solution is delegating our needs to another layer of the system. To
continue our example of logging, a Proxy may log the user requests and a Middleware – the
interservice communication. In many cases one of these generic components is configurable
to record every call to the methods which we need to log – with no changes to the code!
    In a similar way a service may behave as a function: receive all the data it needs in an
input message and send back all its work as an output – and let the database access remain
the responsibility of its caller.




   Replicate it
   Finally, each user of a component can get its own replica. This is done implicitly in
Shards, and explicitly in Service Mesh of Microservices for libraries or Data Grid of
Space-Based Architecture for data.
   Another case of replication is importing the same code in multiple services, which
happens in single-layer Nanoservices.
   Summary
   There are four basic ways to share functionality or data in a system:
   ●​ Deploy everything together – messy yet fast and simple.
   ●​ Place the component in question into a shared service to be accessed over the
      network – slow and less reliable.
   ●​ Let another layer of the system both implement and use the needed function on your
      behalf – easy but generic, thus it may not always fit your code’s needs.
   ●​ Make a copy of the component for each of its users – fast and reliable, but the copies
      are hard to keep in sync.


   Pipelines in architectural patterns
   Several architectural patterns involve a unidirectional data flow – a pipeline. Strictly
speaking, every data packet in a pipeline should:
   ●​ Move through the system over the same route with no loops.
   ●​ Be of the same type, as a part of a data stream.
   ●​ Retain its identity on the way.
   ●​ Retain temporal order – the sequence of packets remains the same over the entire
        pipeline.
   Staying true to all of these points makes Pipes and Filters – one of the oldest known
architectures. Yet there are other architectures that discard one or more of those conditions:


   Pipes and Filters




    Pipes and Filters is about stepwise processing of a data stream. Each piece of data (a
video frame, a line of text, or a database record) passes through the entire system.
    This architecture is easy to build and it has a wide range of applications, from hardware
to data analytics. Though each pipeline specializes in a single use case, it is often possible
to build many different pipelines from the same set of generic components, which is actually
practiced by Linux admins in their use of shell scripts [DDIA].
   Choreographed Event-Driven Architecture




   Relaxing the type and loosening the identity criteria opens the way to Choreographed
Event-Driven Architecture, in which a service publishes notifications about everything it does
which may be of interest to other services. In such a system:
   ●​ There are multiple kinds of events going in different directions, as if several branched
        pipelines were built over the same set of services.
   ●​ A service may aggregate multiple incoming events to publish a single, seemingly
        unrelated, event later, when a certain condition is met. For example, a warehouse
        delivery collects individual orders till it gets a truckload of them, or until the evening
        comes and no new orders are accepted.
   This architecture covers way more complex use cases than Pipes and Filters, because
multiple pipelines are present in the system and because processing an event is allowed to
have loosely related consequences (as with the parcel and truck).


   Command Query Responsibility Segregation (CQRS)




   When data from events is stored for a future use (as with the aggregation above), both
the type and the temporal order are ignored, but the data identity may be retained. A
CQRS-based system separates the paths for write (command) and read (query) requests,
making a kind of data processing pipeline with the database, which stores events for an
indeterminate amount of time, in the middle. It is the database that reshuffles the order of
events, as a record it stores may be queried at any time, maybe in a year from its addition –
or never at all.


   Model-View-Controller (MVC)




    Model-View-Controller completely neglects the type and identity limitations. It is a
coarse-grained pattern where the input source produces many kinds of events that go to the
main module which does something and outputs another stream of events which have no
obvious relation to the input. A mouse click does not necessarily result in a screen redraw,
while a redraw may happen on timer without any user actions. In fact, this pattern conjoins
two separate, short pipelines.


   Summary
    There are four architectures with unidirectional data flow, which is characteristic of
pipelines:
    ●​ Pipes and Filters,
    ●​ Choreographed Event-Driven Architecture (EDA),
    ●​ Command (and) Query Responsibility Segregation (CQRS),
    ●​ Model-View-Controller (MVC).
    The first two, being true pipelines, are built around data processing and transformation,
while for the others it is just an aspect of implementation – their separation of input and
output yields pairs of streams.


   Dependency inversion in architectural patterns
    I am no fan of SOLID – to the extent of being unable to remember what those five letters
mean – thus I was really surprised to notice that one of its principles, namely dependency
inversion, is quite common with architectural patterns, which means that it is much more
generic than OOP which it is promoted for.
    Let’s see how dependency inversion is used at the system level.
   Patterns that build around it




    Both Plugins and the derived Hexagonal Architecture rely on dependency inversion for
the same reason – to protect the core, which contains the bulk of the code, from variability in
the external components it uses. The core operates interfaces (SPIs) which it defines so that
it may not care exactly what is behind the interface.
    It is the nature of the polymorphic components that distinguishes those patterns:
    ●​ Plugins allow for small pieces of code, typically contributed by outside developers, to
         provide customizable parts of the system’s algorithms and decision making.
         Oftentimes the core team has no idea of how many diverse plugins will be written for
         their product.
    ●​ Hexagonal Architecture is about breaking dependency of the core on external
         libraries or services by employing adapters. Each adapter depends both on the
         core’s SPI and on the API of the component which it adapts. As interfaces and
         contracts vary among vendors and even versions of software, which we want to be
         interchangeable, we need adapters to wrap the external components to make them
         look identical to our core. Besides that, stub or mock adapters help develop and test
         the core in isolation.
   Patterns that often rely on it




   A few more patterns tend to use this approach to earn its benefits, even though
dependency inversion is not among their integral features:
   ●​ Microkernel, yet another metapattern derived from Plugins, distributes resources of
      providers among consumers. Polymorphism is crucial for some of its variants,
      including Operating System, but may rarely benefit others, such as Software
      Framework.
   ●​ Top-Down Hierarchy distributes responsibility over a tree of components. If the nodes
      of the tree are polymorphic, they are easier to operate, and there is dependency
      inversion. However, in practice, a parent node may often be so strongly coupled to
      the types of its children that polymorphism becomes impractical.
   ●​ In another kind of Hierarchy, namely Cell-Based Architecture (aka Services of
      Services), each Cell may employ a Cell Gateway and outbound Adapters or
      Ambassador Plugins to isolate its business logic from the environment – just like its
      parent Hexagonal Architecture does for a monolithic core.
   Patterns that may use it




   Finally, two basic architectures, Layers and Services, may resort to something similar to
dependency inversion to decouple their constituents:
   ●​ We often see a higher layer to depend on, and a lower layer to implement a
      standardized interface, like POSIX or SQL, to achieve interoperability with other
      implementations (which is yet another wording for polymorphism).
   ●​ A service may follow the concept of Hexagonal Architecture by using an
      Anti-Corruption Layer or CQRS Views as Adapters that protect it from changes in
      other system components.


   Summary
   Many architectural patterns employ dependency inversion by adding:
   ●​ an interface to enable polymorphism of their lower-level components or
   ●​ Adapters to protect a component from changes in its dependencies.

   These two approaches apply in different circumstances:
   ●​ If you can enforce your rules of the game on the suppliers of the external
      components, you merely define an SPI, and expect the suppliers to implement and
      obey it.
   ●​ If the suppliers are independent and it is your side that adapts to their rules, you
      should add Adapters to translate between your lovely SPI and their whimsical APIs.


   Indirection in commands and queries
    We can solve any problem by introducing an extra level of indirection – states the old
adage. We will not explain how this rule drives deep learning, at least for now. Instead, let’s
concentrate our effort on indirection in communication between services.
    Each component operates its own domain model [DDD] which translates into objects
and/or procedures convenient for use in the component’s subdomain. However, should a
system cover multiple subdomains, the best models for its parts to operate start to
mismatch. Furthermore, they are likely to diverge progressively over time as requirements
heap up and the project matures.
    If we want for each module or service to continue with a model that fits its needs, we
have to protect it from the influence of models of its neighbor components by employing
indirection – a translator – between them.
In a system of subdomain-dedicated Services a service may need to operate entities that are defined in another
service’s subdomain. For example, the financial and recruiting departments’ software operates employees, but the
employee data which each department needs is different. Moreover, it also differs from the employee records in
the HR department which is responsible for adding, editing, and discarding the employees. We don’t want our
accountants to spend their nights seeking the correlation between salaries, birthday horoscopes from HRs, and
MBTI test scores from the recruiters.

    Command (OLTP) systems




   More often than not our system consists of services that command each other: via RPCs,
requests, or even notifications – no matter how, one component makes a call to action which
other(s) should obey.
   In such a case we employ an Adapter between two services, or an Orchestrator when
cooperation of several services is needed to execute our command:
   ●​ An Anticorruption Layer is an Adapter on the dependent service’s side: as soon as
       we call another service, we start depending on its interface, while it is in our interest
       to isolate ourselves from its peculiarities and possible future changes. Thus we
       should better write and maintain a component to translate the foreign interface,
       defined in terms of the foreign domain model, into terms convenient for use within our
       code. Even if we subscribe to notifications, we may also want to have an Adapter to
       transform their payload.
   ●​ An Open Host Service resides on the other side of the connection – it is an Adapter
       that a service provider team installs to hide the implementation details of their service
       from its users. It will typically translate from the provider’s domain model into a more
       generic (subdomain-agnostic) interface suitable for use by services that implement
       other subdomains.
   ●​ An Orchestrator (which can be an API Composer, Process Manager, or Saga
       Orchestrator) spreads a command to multiple services, waits for each of them to
       execute its part, and cleans up after possible failures. It tends to be more complex
       than other translators because of the coordination logic involved.
   Query (OLAP) systems




    There is often another aspect of communication in a system, namely, information
collection and analysis. And it runs into a different set of issues which cannot be helped by
mere interface translation.
    Each service operates and stores data in its own format and schema which matches its
domain model, as discussed above. When another service needs to analyze the foreign data
according to its own domain model, it encounters the fact that the foreign format(s) and
schema(s) don’t allow for efficient processing – in the worst case it would have to read and
re-process the entire foreign service’s dataset to execute its query.
    The solution employs an intermediate database as a translator from the provider’s to the
consumer’s preferred data access mode, format, and schema:
    ●​ A CQRS View resides in the data consumer and aggregates the stream of changes
        published by the data provider. This way the consumer can know whatever it needs
        about the state of the provider without making an interservice call.
    ●​ Data Mesh is about each service exposing a general-use public interface for
        streaming and/or querying its data. Maintaining one often requires the service to set
        up an internal Reporting Database.
    ●​ A Query Service aggregates streams from multiple services to collect their data
        together, making it available for efficient queries (joins).
   A mixed case




    Ambassador Plugins (called Extensions by Uber) employ both logic and data indirection.
When a service needs to modify the behavior of another service, it both writes a Plugin for
the target service and extends its domain events stream with opaque data fields which the
newly created Plugin can operate without consulting its origin service. The host (Plugin’s
target) service passes the extra data fields to the Plugin which processes them and stores
the data it needs in a dedicated table in its host’s database.
    When the service with Plugins has to make a decision, it calls every registered Plugin as
a part of its workflow. The Plugin reads the data it saved to its host’s database, processes it
according to the business rules or its origin subdomain, and returns results – without any
slow and failure-prone interservice calls!


   Summary
    We see that though command-dominated (operational or transactional) and
query-dominated (analytical) systems differ in their problems, the architectural solutions
which they employ to decouple their component services match perfectly:
    ●​ Anticorruption Layer or CQRS View is used on the consumer’s side,
    ●​ Open Host Service or Data Mesh’s Reporting Database is on the provider’s side,
    ●​ Orchestrator or Query Service coordinates multiple providers.
    Which shows that the principles of software architecture are deeper than the CQRS
dichotomy itself.
   Ambiguous patterns
    We’ve seen a single pattern come under many names, as happens with Orchestrator,
and also one name used for multiple topologies, as with Services, which may orchestrate
each other, make a Pipeline, or be components of a Service-Oriented Architecture (SOA).
On top of that, there are several pattern names which are often believed to be unambiguous
while each of them sees conflicting definitions in books or over the web, thanks to Semantic
Diffusion or independent coining of the term by multiple authors. Let’s explore the last kind,
which is the most dangerous both for your understanding of other people and for your time
wasted in arguments.


   Monolith




    The old books, namely [GoF] and [POSA1], described a tightly coupled unstructured
system, where everything depends on everything, as monolithic, which matched the
meaning of the word in Latin – “single stone”.
    Then something evil happened – I believe that the proponents of SOA, backed by the
hype and money which they had earned from corporations, started labeling any
non-distributed system as monolithic, obviously to contrast the negative connotation of that
word to their own most progressive design.
    It took only a decade for the karma to strike back – when the new generation behind
Microservices redefined monolithic as a single unit of deployment – to call the now
obsolescent SOA systems Distributed Monoliths [MP] because their services used to grow
so coupled that they had to be deployed together.
   The novel misnomers, Layered Monolith [FSA] and Modular Monolith [FSA], which
denote an application partitioned by abstractness or subdomain, respectively, add to the
confusion.


   Reactor




    People tend to call any event-driven service a Reactor. In fact, there are three patterns
that describe different threading models for an event-handling system:
    ●​ A Reactor [POSA2] runs each task in a dedicated thread and blocks it on any calls
        outside of the component. That allows for normal imperative programming but is
        resource-consuming and not very responsive or flexible.
    ●​ A Proactor [POSA2] relies on a single thread to serve all the system’s tasks in an
        interleaved manner, just like an OS uses a single CPU core to run multiple
        processes. The resulting non-blocking code is fragmented (thus known as callback
        hell) but it can address any incoming event immediately. This suits real-time control
        systems.
    ●​ Half-Sync/Half-Async [POSA2] is what we know better as coroutines or fibers – there
        are multiple Reactor-like lightweight threads that block on a Proactor-like engine
        which translates between synchronous calls from the user code and asynchronous
        system events.
    In most cases we’ll hear of Proactor being called Reactor – probably because Reactor
was historically the first and the simplest of the three patterns, and it is similar in name to
reactive programming found in Proactor.
   Microkernel




   Microkernel is another notable case. The confusion over it goes all the way back to
[POSA1] which used operating systems as examples of Plugin Architecture. I believe that it
was a mismatch:
   ●​ An operating system is mainly about sharing the resources of producers among
       consumers, where both the producers and consumers may be written by external
       teams. The kernel itself does not feature much logic – its role is to connect the other
       components together.
   ●​ Plugins, on the other hand, extend or modify the business logic of the core – which is
       the sole reason for the system to exist and is in no way “micro-” as it got the bulk of
       the system’s code. In many such systems plugins are utterly optional – which cannot
       be said of OS drivers.
   Thus, here we have two architectural patterns of arguably similar structure
(Microkernel/Plugins of [SAP, FSA] omit 3 of 5 components of the original Microkernel of
[POSA1, POSA4]) but very different intent and action known under the same name.
   Domain Services




   I was told that Domain Services of [FSA] are an incorrect term – because a domain
service is always limited to the domain layer of [DDD] while those of [FSA] also cover the
application and, maybe, infrastructure.
   I believe that both definitions are technically correct, if the difference in the meaning of
domain is accounted for. In [FSA] domain is almost synonymous with a bounded context of
[DDD], while [DDD] more often uses that word for the name of its middle layer which
contains business rules.


   Service-Based Architecture




   [DEDS] calls anything made of services a service-based architecture.
   [FSA] differentiates Microservices and Service-Oriented Architecture, leaving whatever
remains (large subdomain-scale services) under the name of Service-Based Architecture.
   Both definitions are technically correct. One is wider than the other.
   Front Controller




    [PEAA and POSA4] define Front Controller as an MVC (or, more likely, a MVP) derivative
for backend programming. In this pattern multiple web pages share a request processing
component which turns the incoming requests into commands and forwards them to
appropriate page classes.
    The definition from [SAHP] is much more interesting – it describes an Choreographed
Event-Driven Architecture with a Query Service embedded in the first (client-facing) service.
The Front Controller subscribes to notifications from downstream services to know the status
of every request which it has passed to the pipeline.


   Cells




   The fresh Cell-Based Architecture also has multiple definitions.
   ●​ WSO2 defined Cell as a group of services which is encapsulated from the remaining
      system by a Gateway (for incoming traffic) and sometimes Adapters (for outgoing
      traffic) and often uses a dedicated Middleware – causing each Cell, though internally
      distributed, to be treated by other components as a single service. This makes
      designing and managing a large system much simpler by introducing a hierarchy.
   ●​ Amazon promotes its Cells as Shards of the whole system which run in multiple
      geographic regions. That grants fault tolerance and improves performance as each
      client has an instance of the system deployed to a nearby datacenter, but it does not
      have much impact on the organization and complexity of the code.
   This case looks like Amazon’s hijacking and redefining a popular emerging technology,
though I may be wrong about that as I did not investigate the history of the term.


   Nanoservices




     The Nanoservices pattern is another emerging technology and it seems to have never
been strictly defined. Most sources agree that a nanoservice is a cloud-based function
(FaaS), similar to a service with a single API method but, just as with the old good services,
they differ in the ways to use the novel technology:
     ●​ Diego Zanon in Building Serverless Web Applications proposes a single layer of
        nanoservices, each implementing a method of the system’s public API, to be used as
        a thin backend.
     ●​ Here we have nanoservices comprising a Pipeline, similar to Choreographed
        Event-Driven Architecture.
     ●​ Another article proposes to (re)use them in SOA style.
     Moreover, there are a couple of sources that call a nanoservice something totally
different:
     ●​ There is a concept of nanoservice as a module that can run both as a separate
        service and as a part of a binary – allowing for a team to choose if they want their
        system to run as a single process or become distributed. Nano- is because an
        in-process module is more lightweight than a microservice. This idea resembles
        Modular Monolith and Actor Frameworks.
     ●​ And here we have something akin to Space-Based Architecture but it is also called
        Nanoservices – as the proposed framework makes new components so easy to
        create that programmers tend to write many smaller nanoservices instead of a single
        microservice.
    In my opinion, the disarray happened because the notion of making smaller
microservices got hyped but was never adopted widely enough to become an industry
standard, therefore everybody follows their own vision about what “smaller” means.


   Summary
    Several names of architectural patterns cause confusion as the meaning of each of them
changes from source to source. This book aims at identifying such issues and building a
cohesive understanding of software and systems architecture, similar to the ubiquitous
language of [DDD].
   Architecture and product life cycle
    In my practice, a product’s architecture changes over its lifetime. For a R&D, when there
is nobody with relevant experience on the team, it starts small, gradually gains flexibility
through fragmentation, grows and restructures itself according to the ever-changing domain
knowledge and business requirements, then it solidifies as the project matures, and dies
because of performance optimizations and loss of experience as the seasoned programmers
leave. In more mundane projects the first stages may be omitted, as little research needs to
be done, and oftentimes a project is canceled way before its architecture succumbs under its
own weight. Anyway, let’s observe the full life cycle.


   Infancy (proof of concept) – Monolith




   A project in an unknown domain starts humble and small, likely as a proof of concept.
You need to write quickly to check your ideas about how the domain works without investing
much time – as you may oftentimes be wrong here or there, making you rethink and rewrite.
   Childhood (prototype) – Layers




    When you have the thing working, you may start reflecting on the rules and the code
which you wrote. What belongs where, what can be subject to change, which tests will you
need? At this point you clearly see the levels of abstractness: the high-level application
(integration, orchestration) logic, the lower-level domain (business) rules, and the generic
infrastructure [DDD]. Now that you know better the whats and the hows, you divide the code
(either old or rewritten from scratch) into Layers or Hexagonal Architecture to make it both
structured and flexible, yet still without a heavy development overhead caused by interfaces
between subdomains.


   Youth (development of features) – fragmented architectures




    As you acquire domain experience, you start discerning subdomains (or bounded
contexts [DDD]) and isolating them to reduce the complexity of your code. The layered
structure turns into a system of subdomain-dedicated components: modules, services,
device drivers – whatever you used to name them throughout your career. The actual
architecture follows the structure of the domain, with Layered Services, Orchestrated
Services, and Top-Down Hierarchy among common options. The fragmentation of the
system enables development by multiple teams with diverse technologies and styles,
reduces the ripple effects of changes, and helps testability. However, use cases for the
system as a whole become harder to understand and fix – if only because they traverse the
parts of the code owned by multiple teams – which is not extremely bad given you have
enough humanpower to do the work.


   Adulthood (production) – ad-hoc composition




    As the product enters the market, its development tends to slow down with more
attention given to corner cases and user experience. Some (often the most active) people
are going to get bored and leave the project, while your understanding of the domain
changes again based on user experience and real-life business needs [DDD]. You may find
that some of the components which you have designed as independent become strongly
coupled, and you are lucky if they are small enough to be merged together – this is where
the fragmentation from the previous stage pays off. Other parts of the system may outgrow
the comfort zone of programmers and need to be subdivided. The architecture becomes
asymmetrical and pragmatic.


   Old age (support) – back to Layers




    When active development ceases, you lose even more people and funding as you drift
into the support phase. You are unlikely to retain your best programmers – you’ll get novices
or even an outsourced team instead. They will struggle to retain the structure of the system –
with its mass of hacks from the previous years – against progressively more weird requests
from the business and customers whose natural desires have already been satisfied. That
will cause many more hacks to be added – and components coupled or merged for the
hacks to land – bringing the architecture back to Layers, though this time heavily oversized
layers.


   Death (the ultimate release) – Monolith




   If the project is allowed to die, it may still have a chance for a final release which aims at
improving performance and leaving a golden standard for the generations of users to come.
Heavy optimizations will likely require merging the layers to avoid all kinds of communication
overhead, reverting the system back to Monolith.


   So it goes
    Even though I have observed the cycle of architecture expanding and collapsing in
embedded software, I believe that these forces apply to most kinds of systems. First you
need to go quickly and interfaces are a burden. Then you need the extra flexibility that they
provide to reserve space for future design changes. And as the flow of changes ceases, you
may optimize the flexibility away to make programming easier and the code smaller and
faster. However, the last transition is not always applicable: a distributed system will oppose
compacting if it was written in diverse programming languages or needs specialized
hardware setups for proper operation.


   Going back in time
     It can happen that you need to step back through the life cycle – for example, when the
domain itself changes drastically: a new standard emerges or the management decides that
your application for washing machines fits coffee machines pretty well, as they are basically
doing the same things: heating water, adding powder, and stirring – yet you have never
wrote software for coffee machines before, thus you are back to the R&D phase.
     In such cases it may be easier to rewrite the affected components from scratch rather
than try to rejuvenate and refit the old code. Remember that you keep your experience –
what was originally implemented as an improvised hack will be accounted for in the
redesigned architecture. This means that every time a component is rewritten adds to its
longevity as its architecture fits the domain more closely and needs fewer hacks (which are
inflexible and confusing by definition) to get to production.
   Real-world inspirations for architectural patterns
    As architectural patterns are generally technology-independent, they must mostly be
shaped by the foundational principles of software engineering. And because the same
principles are likely at work at every level of a software system, we may expect similar
structures to appear on many levels of software, given similar circumstances – which are not
always attainable, for the system-wide scope (which means that there are multiple clients
and libraries) and distributed nature (which deals with faults of individual components) of
many patterns of systems architecture don’t have direct counterparts in smaller
single-process software. Thus we expect to observe the fractal nature for the more generic
patterns while narrowly specialized ones are present at only one or two scopes of software
design.
    Another thought to consider is that it’s not in human nature to invent something entirely
new – we are much more adept in imitating and combining whatever we see around us. That
is why it’s so hard to find a genuine xenopsychology in literature or movies – to the extent
that the eponymous Alien is just an overgrown parasitoid wasp. Hence there is another
pathway to pursue – identifying the patterns which we know from software engineering in the
world around us, as the authors of [POSA2] did decades ago.
    Let’s go!


   Basic metapatterns
    The basic topologies lay the foundation for any system by paving ways to divide it into
components to conquer its complexity. We are going to observe them everywhere around
us:


   Monolith




   Monolith stands for encapsulation – we use the thing without looking inside:
   ●​ You interact with your dog (or your smartphone) through their interface without
      thinking of their internals.
   ●​ A function exposes its name, arguments and, probably, some comments. The
      implementation is hidden from its users.
   ●​ An object has a set of public methods.
   ●​ A module or a library exports several functions for use by its clients.
   ●​ A program is configured through its command line parameters and managed through
      its CLI. We don’t care how the Linux utilities (e.g. top or cat) work – we just run them.
●​ A whole distributed system may be hidden behind a web page in your browser – and
   you never imagine its complexity unless you have worked on something of a kind.


Shards




Shards is about having multiple instances of something, which often differ in their data:
●​ A company employs many programmers to accelerate development of its projects.
●​ Carrying two mobile phones from different operators fits this pattern as well.
●​ This is how they make modern processors more powerful: by adding more cores, not
   by clocking them faster.
●​ Objects in OOP are the perfect example of having multiple instances that vary in their
   data.
●​ Running several shells in Linux is a kind of sharding.
●​ A client application of a multi-user online game is a shard as well.


Layers




Layers is the separation of responsibilities between external and internal components:
●​ In winter we wear soft clothes on our body, a warm sweater over them, and a
   wind-proof jacket as the external layer.
●​ An object comprises high-level public methods, low-level privates, and data.
●​ An OS has a UI which runs over user-space software over an OS kernel over device
   drivers over the hardware.
●​ Your web browser executes a frontend which communicates to a backend which
   uses a database.
   Services




   Services boil down to composition and separation of concerns:
   ●​ We have legs, arms, and other narrowly specialized members.
   ●​ A gadget contains specialized chips for the activities which it supports.
   ●​ [GoF] advocates for an object to incorporate smaller, specialized objects
      (composition over inheritance).
   ●​ Applications often delegate parts of their logic to specialized modules or libraries.
   ●​ An OS dedicates a driver for each piece of hardware installed. Moreover, it provides
      many tools to its users – instead of tackling all the user needs within the kernel.
   ●​ [DDD] describes the way to subdivide a large system into (hopefully) loosely coupled
      components.


   Pipeline




   Pipeline is about the stepwise transformation of data:
   ●​ The pattern got its name from real-world plumbing.
   ●​ You’ll see similar arrangements in cellular metabolism.
   ●​ It is the foundation of functional programming.
   ●​ Linux command line tools are often skillfully chained into pipelines.
   ●​ Hardware is full of pipelines: from CPU and GPU to audio and video processing.
   ●​ Finally, a UI wizard passes its users through a series of screens.


   Extension metapatterns
  An extension pattern encapsulates one or two aspects of the system’s implementation. It
may appear only at the design levels which have those particular aspects:
Middleware




A Middleware abstracts scaling and/or intercommunication:
●​ The network of post offices is a middleware – you push a letter into a mailbox and it
   automagically appears at its destination’s door.
●​ A bus depot may mean a bus garage which deploys as many buses as needed to
   service the traffic or a bus station where people come to have a ride, regardless of
   the exact vehicle model they’ll take.
●​ Hardware is full of another kind of buses that unify means of communication.
●​ TCP and UDP sockets hide the details of the underlying network.
●​ A distributed actor framework allows an actor to address another actor without
   knowing where it is deployed.


Shared Repository




A Shared Repository provides data storage and/or data change notifications:
●​ Everybody in the room may use a blackwhiteboard to express and exchange their
   ideas.
●​ An Internet forum works in a similar way – people post their arguments there for
   others to see them and get notified on answers.
●​ RAM and CPU caches are kinds of shared repositories. CPU caches are kept
   synchronized through notifications.
●​ Observer [GoF] is about getting notified when a shared object changes.
●​ Services or service instances may share a database.
   Proxy




    A Proxy isolates a system from its environment by translating between the internal and
external protocols and/or implementing generic aspects of communication:
    ●​ You may need a translator to understand foreign people or have a secretary to deal
       with routine tasks. A local guide combines both roles.
    ●​ An adapter makes several hardware plugs (or software frameworks) mutually
       interoperable.
    ●​ Your Wi-Fi router is a proxy between your laptop and the Internet.
    ●​ A compiler is a kind of a proxy between source code and bytecode.


   Orchestrator




   An Orchestrator integrates several components by implementing high-level use cases
and/or keeping the components in sync:
   ●​ A taxi driver orchestrates their car’s internals.
   ●​ A Facade [GoF] provides a high-level interface for a system while a Mediator [GoF]
       integrates a system by spreading the changes initiated by the system’s components.
   ●​ A linker composes a working program out of disjunct modules.
   Sandwich




    In Sandwich a varied and segmented layer with the most valuable code is operated and
held in place by other, cohesive layers:
    ●​ A sandwich is an obvious example.
    ●​ This is how we make down jackets and thermal insulation in general.
    ●​ A cell membrane which includes many transporters and receptors looks exactly like
        that.


   Fragmented metapatterns
   A fragmented topology uses small specialized components to approach a case which is
hard to resolve with more generic means. The high degree of specialization limits the
number of available examples:


   Polyglot Persistence




   Polyglot Persistence is about having multiple containers for data:
   ●​ A warehouse or a cargo ship has dedicated storage areas with separate facilities for
      combustible, toxic, and frozen goods.
   ●​ A computer has CPU caches, RAM, flash, and hard drives for temporary or
      permanent data storage.
   ●​ There are map, list, and array – each with its pros and cons. A large class would
      often use two or three kinds of containers, and not without reason.
   Backends for Frontends




   Backends for Frontends is about treating different kinds of clients individually:
   ●​ A bank is likely to reserve a couple of employees to serve rich clients.
   ●​ A Wi-Fi router has many management interfaces: web, mobile application, CLI, and
      probably TR-069.
   ●​ A multiplayer game may provide both desktop and mobile client applications.


   Service-Oriented Architecture




   SOA applies OOP techniques, including component reuse, to deal with complex
systems:
   ●​ That’s what you have inside your car. Many of its internals rely on the car’s battery for
      power supply instead of having a small battery installed inside every component.
   ●​ Cities are built in the same way – schools, markets, and railways serve multiple
      houses.
   ●​ It’s the same with user space of operating systems: there is a shared UI framework
      which interfaces with as-many-as-needed applications, each of which calls shared
      libraries (DLLs).
   Hierarchy




   Hierarchy distributes system’s complexity over multiple levels:
   ●​ This is how large companies and armies are managed.
   ●​ Large projects are made of services which contain modules which contain classes
      which contain methods.


   Implementation metapatterns
   An implementation metapattern highlights the peculiar internal arrangements of a
component. Such patterns are deeply specialized:


   Plugins




    Plugins make a component’s behavior flexible through delegating its parts to small
external additions:
    ●​ This is how we use tools for our work – a man becomes a digger when given a
       shovel.
    ●​ Strategy [GoF] is the thing.
Hexagonal Architecture




Hexagonal Architecture protects the internals of a system from its environment:
●​ A drill or a screwdriver has replaceable bits.
●​ A living cell is encapsulated by its membrane and relies on protein adapters for
   interactions with its environment. A kind of Hexagonal Architecture was named after
   it.
●​ OS Abstraction Layer and Hardware Abstraction Layer in embedded systems or
   Anti-Corruption Layer in [DDD] are all about that.
●​ The impure/pure/impure sandwich of functional programming is closely related. Here
   also, the core of the system cannot change anything outside of itself directly (any
   external communication relies on adapters) and it is deterministic if single-threaded.


Microkernel




Microkernel shares the goods of resource providers among resource users:
●​ It’s like a bank that takes money from the rich to distribute them among the poor.
●​ This is what an OS is for. Its scheduler shares the CPU, the memory subsystem
   shares RAM, while the device drivers provide access to the peripherals.
●​ Cloud services are based on sharing computational resources among clients.
   Mesh




   Mesh resembles grassroots movements – self-organization and survival through
redundancy:
   ●​ Ants and bees are small, autonomous, and efficient. Their strength comes from their
      numbers.
   ●​ Road networks and power grids don’t collapse if some of their components are
      damaged as they are highly redundant.
   ●​ Torrents, mobile communications, and the Internet infrastructure are known for their
      robustness.


   Summary
    Architectural patterns have parallels in the natural world, our society and/or different
levels of computer hardware and software. Learning about them helps us feel the driving
forces behind the patterns and be more flexible and creative in both using the patterns which
we already know and in devising new ones.
   The heart of software architecture
    As the visible world boils down to protons and neutrons which stick together in various
combinations, so too does the entirety of software architecture as a field of endeavor grow
from an interplay of cohesion and decoupling.


   Cohesers and decouplers
    Any project carries many constraints (forces), some of which want for certain parts of its
code to be kept together (cohesive) while others push to have them torn apart (decoupled).
Their balance and the resulting optimal architecture is very fluid as each of the forces in
action depends on the current circumstances, the project’s history, and its expected
evolution.


   Code structure and the level of pain
   Let’s explore how a force influences the structure of a project. Consider the clarity of
code which determines development velocity:




    When you have 10 lines of business logic, you are likely to write them down as a simple
script. Separating them into classes or deploying 5 services, each running 2 lines of code, is
an overkill which would make the complexity of your infrastructure much higher than that of
the task on hand.
    At 100 lines of code you are likely to be more comfortable with procedures or even
classes to divide the code into, as keeping everything together starts to hurt. You switch from
the most cohesive implementation to another one, decoupled to an extent. Though the latter
is more complex at its core, it allows for less painful growth because it encompasses smaller
components.
    A file of 5 000 lines is hard to read – you need to separate it into modules, each of which
contains classes, which contain methods, which contain the code. You are building yet
another level of the hierarchy to keep the number of items in each piece (lines in a method,
methods in a class, classes in a module) comfortably small.
    At about 100 000 lines you may start considering further separation of your project into
services – as, you know, there are merge conflicts, or it takes a while to compile and test the
whole codebase… anyway, at that point very few people comprehend the whole thing in
detail, thus the benefits of having the entire codebase co-located (monorepo) are diminishing
while the new drawbacks emerge.


   Building a hierarchy
    As we see from the example above, code clarity favors cohesiveness (everything
together) for smaller codebases but decoupling (parts separated with narrow interfaces) for
larger projects. We can state that the direction the force under review (namely, clarity)
pushes us in depends on the project’s size. That is not a unique case – many forces work
this way, resulting in the famous Monolith vs Microservices complexity diagram.
    Such a behavior is common for architectural forces and, by the way, it is also the case
with editing sorted data. Array is the most efficient data structure for a small collection (up to
about 1 000 elements) while anything larger requires a hash map or B-tree (hierarchy of
arrays). Just as a database splits oversized arrays because they are too slow to edit, the
human mind is inefficient with large collections of similar items and wants them to be
restructured into a hierarchy. When we look into a service, we see only the classes it
contains. When we examine a class, we check the list of its methods, not those of
surrounding classes. And when we open a method, we try to understand how its lines of
code work together. This is the way humans fight complexity – by selecting a segment at one
level of abstraction and ignoring everything around.




    A hierarchy inherently adds some inconvenience – traversing levels of a B-tree slows
down operations, and a project with many files takes time to grasp – which is why we avoid
deep hierarchies in smaller projects (or datasets) – yet that is still a very low cost for having
every individual component (a method, class, or module in a project; an array in a B-tree)
stay reasonably small and simple thanks to the distribution of the overall complexity (or data)
over the hierarchy.


   Bidirectional forces
    Among the forces that lead to a preference for decomposition of a project into segments
of certain size are:
    ●​ Clarity – as discussed above.
    ●​ Development velocity – programmers are very productive when they know their code
        and don’t waste their time on communication. Still, there is a productivity limit for a
        single person, and if you want your project to be developed faster than that, you need
        to divide it among several teams, sacrificing individual performance for brute force.
    ●​ Throughput – on one hand, interservice communication is suboptimal because of the
        associated networking and serialization. On the other hand, there is a limit for a
      single server’s performance as more powerful hardware is too expensive. It is
      cheaper to install several commodity servers and accept a communication penalty
      than keep the entire system running on a single high-end machine to avoid
      networking.
   ●​ Latency – it is poor for a distributed system, but is not much better for a large
      monolith that may deadlock. Ideally, you should extract the latency-critical part into a
      dedicated small component placed close to the input and output hardware.
   ●​ Security – a single process is easier to audit and secure than a system of services.
      However, as a service grows, it may develop multiple interfaces and assimilate many
      libraries. Eventually, protecting that mishmash becomes much harder than creating a
      secure perimeter around a distributed system.


   Cohesers
   Other forces predominantly push you towards merging all your code and data together:
   ●​ Debuggability – it is hard to debug a distributed system. You need to investigate logs
      and attach your debugger to several services which may be written in different
      programming languages. Debugging a single process, even 10 MLoC in size, is
      almost always easier (except when it is poorly documented).
   ●​ Data consistency – when everything runs in a single thread, you don’t have to care
      about data races, lost packets, or idempotence. The CAP theorem is on your side.
   ●​ Data analysis – it is hard to collect data from multiple sources. You cannot use SQL
      joins. Nevertheless, at some point in the distant future, you may still reach the
      performance limit of your single database, in theory making data analysis a kind of
      bidirectional force.


   Decouplers
   And there can be forces which try to keep your code fragmented:
   ●​ Variability – if your project needs to satisfy many conflicting requirements, it is very
      hard to achieve that with a uniform codebase running in a single process.
   ●​ Location – you may need to run parts of your system on its end users’ devices, in
      regional data centers, or even on specialized hardware.
   ●​ Organizational structure – according to Conway’s law, forcing everyone to work on a
      shared component is among the top team performance killers, especially when
      different time zones are involved.


   Expansion and contraction




    As was discussed previously, when you start a project by building a PoC or prototype,
you have little code and must move quickly. Most of the decouplers are not there and the
bidirectional forces favor cohesion, thus you don’t waste your time on extra interfaces or
fine-grained services. You don’t have multiple teams to fall prey to Conway’s law.
    As soon as the prototype is approved, it’s time to prepare for iterative development of a
project which nobody comprehends in advance. Requirements will change many a time.
Libraries and frameworks may not work as expected. The external services which you rely
on may die or change. Your team members may leave or, worse, be eager to try a novel
technology. You need all the flexibility in the world, and flexibility comes through decoupling.
But you also rely on your speed to remain ahead of competitors, therefore you cannot go too
far because decoupling is not free. You try to imagine what may change in the future and
prepare by isolating the would-be affected parts behind well-defined interfaces.
    As your software matures, the flow of changes slows down and the business becomes
more predictable or, rather, more familiar. You observe that some of the interfaces which
you’ve added have never been put to real use – they just make the project more complex –
which means that you pay for decoupling without earning its benefits. Others have been
found to be too restrictive and were removed. Thus the system begins to contract, burning
the flexibility it no longer needs while also growing in directions that were not originally
expected.
    Finally, you move to the support phase. The best programmers leave for more active
projects. Whoever replaces them does not know the code. The remaining flexibility
decomposes in favor of quick hackarounds. What remains is an ugly cohesive
evolutionary-shaped mess, created through generations of ad-hoc patches.


    Deconstructing patterns
    Imagine a dungeon with dragons. It is made of halls connected by tunnels. Each hall is
cohesive. Tunnels are narrow interfaces that decouple them. A hall is amorphous – it can
have any shape but it cannot open to another hall except through a tunnel – such are the
rules of the game. The tunnels both restrict the freedom of the halls and interconnect them.


    SOLID principles
    If cohesion and decoupling dictate software architecture, they should surface in its
principles. Let’s take a look at SOLID:
    ●​ The single responsibility principle, also known as do one thing and do it well, is a
        general advice for keeping unrelated functionality decoupled.
    ●​ The open-closed principle and Liskov substitution principle decouple the logic of the
        parent class or the code that uses it, respectively, from the functionality of its
        subclasses.
    ●​ The interface segregation principle decouples independent parts of an object’s
        interface.
    ●​ The dependency inversion principle decouples an object’s users from its
        implementation.
    Please beware that each of those principles in and of themselves invokes decoupling
which is not free – your software may end up having too many moving parts and strict rules
to remain easy to read and support.

When we choose between cohesion and decoupling, we choose between a single component and a pair of
components connected through a constraint rule. The more decoupling, the more components and rules we have
to handle. Sooner, rather than later, the number of individual components and rules will overwhelm any developer.
   Gang of Four patterns
    Let’s now discuss something more practical, namely the [GoF] patterns which seem to
be ingenious, yet hacky, ways for rearranging the roles in your code. They override ordinary
OOP rules, which is useful when you need extra flexibility. For example, the creational
patterns interfere with the normally cohesive select type – create – initialize – use sequence
of operating an object.

   Some patterns provide a basic decoupling:
   ●​ Adapter translates between two interacting components so that they may evolve
      independently.
   ●​ Observer decouples an event from the reactions which it causes by registering the
      event handlers at runtime.
   ●​ Chain of Responsibility separates the method invocation from the method execution.
      A client’s calling a method of an object runs the corresponding method of another
      object.

    Others break the functionality or data of a class into two or more parts, juggling them at
runtime:
    ●​ Proxy separates an object’s representation from its implementation, enabling lazy
       loading or remote access.
    ●​ Flyweight extracts an immutable data member of a class and merges multiple
       instances of that identical data to save memory.
    ●​ Strategy and Decorator decouple a dimension of an object’s functionality to allow
       runtime changes in or composition of the object's behavior, respectively.
    ●​ State separates an object’s behavior into multiple classes based on the object’s
       current state.
    ●​ Template Method decouples several aspects of a class’s behavior from its main
       algorithm and envelops the variations of those aspects into subclasses.
    ●​ Bridge separates a high-level hierarchy of classes from their low-level
       implementation details which may comprise an orthogonal hierarchy.
    ●​ Memento decouples the lifetime of an object’s state from the object itself.

   On the other hand, several patterns gather separate components together:
   ●​ Command collects all the data required to call a method.
   ●​ Mediator is a cohesive implementation of multi-object use cases.
   ●​ Composite and Facade represent multiple objects as a cohesive entity. A Composite
      broadcasts a call made to its interface to every object which it contains, while a
      Facade orchestrates the subsystem which it wraps.
   ●​ Abstract Factory and Builder encapsulate type selection and initialization for several
      related hierarchies, so that the client code gets objects from a consistent set of types.
      On top of that, a Builder cross-links the objects it creates into a cohesive subsystem,
      which is then returned to the builder’s client as a whole.
    The remaining patterns pick an aspect or two of an object’s behavior and move them
elsewhere:
    ●​ Iterator moves the code for traversal of a container’s elements from the container’s
       clients into the container’s implementation, decoupling the clients from the iteration
       algorithm.
    ●​ Visitor aggregates the actions that a client needs to perform on each kind of object in
       a hierarchy, decoupling them from the classes that constitute the hierarchy.
    ●​ Interpreter decouples client scenarios from the rest of the system by having them
       written in a dedicated language and run in a protected environment.
    ●​ Prototype binds the type selection and initialization together and decouples them
       from the object creation.
    ●​ Singleton binds the creation and initialization of a global object to every call of its
       methods.
    ●​ Factory Method decouples the initialization from type selection and hides both from
       the class’s users.

   As we see, every [GoF] pattern boils down to binding (making cohesive) and/or
separating (decoupling) some kind of functionality or responsibilities.


   Architectural metapatterns
    Finally, let’s close the book by iterating over the metapatterns and looking into their roots
through the lens of unification and separation.




   Basic architectures:
   ●​ Monolith keeps everything together for quick and dirty projects:
      ○​ Total cohesiveness results in low latency, cost-efficient performance, and easy
          debugging.
   ●​ Shards slice a large-scale application into multiple instances:
      ○​ Decoupling the instances enables scaling but sacrifices the consistency of shared
          data.
●​ Layers separate the high-level code from the low-level implementation:
   ○​ Cohesion within a layer makes it easy to implement and debug.
   ○​ Decoupled layers may vary among themselves in technologies and properties,
      but are somewhat slower and hard to debug in-depth.
●​ Services divide a complex system into subdomains:
   ○​ Cohesiveness within a service keeps it simple and efficient when it does not need
      to consult with other services.
   ○​ Decoupling enables the development of larger codebases by multiple specialized
      teams but any global use cases become complicated.
●​ Pipeline segregates data processing into self-contained steps:
   ○​ Decoupling simplifies reassembling or expanding the system but increases its
      latency.




Grouping related functionality:
●​ Middleware separates the implementation of communication and/or instance
   management from the business logic:
   ○​ The cohesive communication layer is not only reliable, but also uniform, which
       makes it easy to learn.
   ○​ Decoupling the communication concerns from the business logic simplifies the
       latter.
●​ Shared Repository dissociates data from code, enabling data-centric programming:
   ○​ Cohesive data is consistent and easy to handle.
   ○​ Decoupled business logic can be scaled or subdivided independently of the data.
●​ Proxy mediates between a system and its clients, taking care of some aspects of
   their communication:
   ○​ A cohesive edge component is easier to manage and secure.
   ○​ Decoupling generic aspects simplifies the business logic but usually increases
       latency.
●​ Orchestrator collects a multitude of complex use cases into a dedicated layer:
   ○​ Cohesive use cases are easy to comprehend and debug.
   ○​ Decoupling the use cases from the domain logic allows for variation in
      technologies but increases latency and complicates in-depth debugging.
●​ Sandwich distantiates both control and data from the domain rules, which become
   segmented:
   ○​ Cohesive use cases and data integrate the system.
   ○​ Decoupling the subdomain components from each other and from the
      system-wide layers keeps every part of the system reasonably small and
      independent.




Decoupled topologies:
●​ Layered Services first decouple the subdomains, and then the layers within each
   subdomain:
   ○​ Decoupled subdomains allow for multi-team development and large codebases
      but complicate global use cases. Decoupled layers enable variation in
      technologies within a subdomain and limit interdependencies between
      subdomains to a single layer.
●​ Polyglot Persistence divides data among multiple data stores:
   ○​ Decoupling improves performance through data store specialization at the cost of
      consistency.
●​ Backends for Frontends dedicate one or two components (a Proxy and/or
   Orchestrator) to each kind of client.
   ○​ Decoupling allows for customization on a per-client-type basis but makes it hard
      to share functionality among the clients.
●​ Service-Oriented Architecture first segregates a large system into layers, then
   subdivides each layer into services:
      ○​ Decoupling layers strangely enables reuse as any component of an upper layer
         can access every component below it. Decoupling services within the layers
         allows for multi-team development. Drawbacks include high latency, system
         complexity, and interdependencies.
   ●​ Hierarchy recursively separates general and specialized logic, tackling complexity:
      ○​ Cohesive general and subdomain-specific business logic helps readability and
         debugging.
      ○​ Decoupled layers and subdomains allow for modification and expansion of local
         functionality at the cost of performance.




   Component implementation:
   ●​ Plugins separate customizable aspects of a system’s behavior:
      ○​ Decoupling several aspects of a system allows for it to be fine-tuned but requires
         careful design and may lower performance.
   ●​ Hexagonal Architecture isolates the business logic from its external dependencies:
      ○​ Decoupling protects from vendor lock-in and supports automatic testing at the
         cost of lost optimization opportunities.
   ●​ Microkernel mediates between resource consumers and resource producers:
      ○​ Cohesive resource management optimizes resource usage.
      ○​ Decoupling allows for seamless replacement of resource providers.
   ●​ Mesh aggregates distributed components into a virtual layer:
      ○​ Virtual cohesion hides the complexity of distributed communication from the client
         code.
      ○​ Actual decoupling (distribution) of the nodes enables scaling and fault tolerance.


   Choose your own architecture
   Now that we’ve seen patterns decomposed into decoupling and cohesion, we can try
reconstructing architecture based on your project’s needs.


   Project size
    The project’s expected size is among the main determinants of the project’s architecture
as both overgrown components and excessive fragmentation handicap development and
maintenance. A moderate number of components of moderate size is the desired zone of
comfort.
    Therefore, a one day task will likely be monolithic, a man-month of work needs layering,
while anything larger than that calls for at least partial separation into subdomain modules or
services. Very large projects may require further subdivision into Service-Oriented
Architecture or Cell-Based Architecture.
   Any inherent decoupling within your domain is another factor to consider in the initial
design. For example, the layer with domain logic is very likely to comprise independent
subdomains which naturally make modules or services at next to no development or runtime
cost (see Sandwich). Likewise, Top-Down Hierarchy is a good fit for a hierarchical domain. A
domain that builds around stepwise processing of data or events may be modeled as a
Pipeline, which is a very flexible architectural style.




     The number of teams you start the project with is also important. For the teams to be as
efficient as possible you want them to be almost independent. As every team gets ownership
of one or two components, you must assure that the architecture has enough modules or
services for the teams to specialize, because anything shared will likely become a
bottleneck. For example, you can hardly employ more than 3 teams with a layered
architecture as there are only so many layers in any system. Thus, having a large number of
teams strongly hints at Services, Pipeline, SOA, or Hierarchy.
     If not all the teams are available from day one, it is still preferable to initially set up
component boundaries for the prospective number of teams because subdividing an already
implemented component is a terrible experience. However, it may be easier and safer for
now to leave all the components running within a single process (as modules) to avoid the
overhead of going distributed and have less trouble moving pieces of code around as
needed (as new requirements often make a joke of your original design). You should be able
to turn modules into services through moderate effort once that becomes an imperative.
   Domain features
    We have already seen above that hierarchical or pipelined domains enable the use of
corresponding architectures. There is more to it.
    Sometimes you expect to have many complex use cases which cannot be matched to
your subdomains because every scenario involves multiple components, thus spreading
over the entire system. You would usually collect the global use cases into a dedicated
component – an Orchestrator. And if the Orchestrator grows out of control, it is subdivided
into layers or services.
    Other systems are built around data. You cannot split it into private databases because
almost every service needs access to the whole, which necessitates a Shared Repository, or
the highly performant Space-Based Architecture.




    Once you go distributed, you will likely employ a Middleware to centralize the
communication between your services. And you will have various Proxies, such as a
Firewall, a Reverse Proxy, and a Response Cache. You may even deploy a Proxy per kind
of client if the clients vary in their protocols, resulting in Backends for Frontends (BFF).
   Runtime performance
    Moreover, there are non-functional requirements, such as performance and fault
tolerance.
    High throughput is achieved by sharding or replicating your business logic or even your
data. Sharding also helps process huge datasets while replication improves fault tolerance.
Space-Based Architecture replicates the entire dataset in memory for faster access.




   Alternatively, you may use several specialized databases (Polyglot Persistence) or
redesign a highly loaded part of your system as a self-scaling Pipeline.
   Scalability under uneven load is achieved through Function as a Service (Nanoservices),
Service-Mesh-based Microservices and, to a greater extent, Space-Based Architecture.




    Fault tolerance requires you to have replicas of every component, including databases,
ideally over multiple data centers. If you are not that rich, be content with Actors or Mesh.
      Low latency makes you place simplified first response logic close to your input, leading
to:
      ●​ Model-View-Presenter or Model-View-Controller pattern families for user interaction.
      ●​ Layers with strategy injection for single hardware input.
      ●​ A Hierarchy for distributed control systems such as IIoT.
   Flexibility
   If your product needs customization, you go for Plugins.
   If it is to survive for a decade, you need Hexagonal Architecture to be able to swap
vendors.
   If you mediate between resource or service providers and consumers, you build a
Microkernel.




    When your teams develop services and you want them to be less interdependent, you
insert an Anticorruption Layer, Open Host Service, or CQRS View between them.
   When you have built a large system and really need that thorough data analytics,
consider implementing a Data Mesh.




   Every domain is unique
    No one-size-fits-all. Embedded projects or single-player games don’t have databases
and run in a single process. High Frequency Trading bypasses the OS kernel to save
microseconds. Middleware and distributed databases care about quorum and leader
election. Huge-scale data processing must account for bit flips. A medical device should
never crash. Banks store their history forever for external audits.
    There is no universal architecture. No silver bullet pattern. Patterns are mere tools. Know
your tools and choose wisely.


   So it goes
    Software architecture lies lifeless in my hands, devoid of its magical colors, like the dead
iguana.
                         Part 7. Appendices
   Though I don’t think that you should be reading this, this book contains a few useful
appendices:
   ●​ The list of books referenced in the text. Many of them are actually good to read.
   ●​ The list of evolutions of architectures. It is very boring to read and should rather be
      consulted as need arises.
   ●​ A short description of the structure of the metapattern chapters.
   ●​ The glossary, probably redundant.
   ●​ The history of changes (revisions).
   ●​ The index of patterns described in the book. This one may be handy.


   Appendix A. Acknowledgements.
    I remember Avraham Fraenkel of DSPG who showed me what a true manager is like.
    Thanks to Alexey Nikitin and Maxim Medvedev of Keenetic who let me design a
subsystem from scratch and see how it fared through years of heavy changes.
    It was from discussion with Sherry Ignatchenko aka IT Hare that I learned the difference
between control and data processing systems. Mark Richards read my previous series of
articles and encouraged me to press on with the classification of patterns. Kiarash Irandoust
noticed my articles on Medium and invited me to publish them in ITNEXT where many more
people could see them.
    Thanks to Max Grom and other participants of the Ukrainian software architecture chat
for hours of heated discussions about the meaning of patterns, which resulted in several
analytical chapters of the book, and also for guiding me through the intricacies of DDD.
Thanks to Vitaliy Ovetskyy for reviewing this book.
    Many thanks to Lars Noodén for editing the entire book and all its new chapters.

    I must thank my mother and our neighbor Halyna for helping me throughout the war.
Thanks to Yaroslav for his support.
    I want to thank everybody who prayed for me.
    This book was made possible by many people who sacrificed their happy years, their
limbs, and their lives to protect those who stayed behind.
   Appendix B. Books referenced.
DDD – Domain-Driven Design: Tackling Complexity in the Heart of Software. Eric Evans.
Addison-Wesley (2003). (Most of these patterns are also well-described in [LDDD])
DDIA – Designing Data-Intensive Applications: The Big Ideas Behind Reliable, Scalable, and
Maintainable Systems. Martin Kleppmann. O’Reilly Media, Inc. (2017).
DDS – Designing Distributed Systems: Patterns and Paradigms for Scalable, Reliable
Services. Brendan Burns. O’Reilly Media, Inc. (2018).
DEDS – Designing Event-Driven Systems: Concepts and Patterns for Streaming Services
with Apache Kafka. Ben Stopford. O’Reilly Media, Inc. (2018).
EIP – Enterprise Integration Patterns. Gregor Hohpe and Bobby Woolf. Addison-Wesley
(2003).
FSA – Fundamentals of Software Architecture: An Engineering Approach. Mark Richards
and Neal Ford. O’Reilly Media, Inc. (2020).
GoF – Design Patterns: Elements of Reusable Object-Oriented Software. Erich Gamma,
Richard Helm, Ralph Johnson, and John Vlissides. Addison-Wesley (1994).
LDDD – Learning Domain-Driven Design: Aligning Software Architecture and Business
Strategy. Vlad Khononov. O’Reilly Media, Inc. (2021). (Duplicates [DDD] thus I marked as
[LDDD] only patterns not covered by [DDD])
MP – Microservices Patterns: With Examples in Java. Chris Richardson. Manning
Publications (2018).
PEAA – Patterns of Enterprise Application Architecture. Martin Fowler. Addison-Wesley
Professional (2002).
POSA1 – Pattern-Oriented Software Architecture Volume 1: A System of Patterns. Frank
Buschmann, Regine Meunier, Hans Rohnert, Peter Sommerlad and Michael Stal. John Wiley
& Sons, Inc. (1996).
POSA2 – Pattern-Oriented Software Architecture Volume 2: Patterns for Concurrent and
Networked Objects. Douglas C. Schmidt, Michael Stal, Hans Rohnert, Frank Buschmann.
John Wiley & Sons, Inc. (2000).
POSA3 – Pattern-Oriented Software Architecture Volume 3: Patterns for Resource
Management. Michael Kircher, Prashant Jain. John Wiley & Sons, Inc. (2004).
POSA4 – Pattern-Oriented Software Architecture Volume 4: A Pattern Language for
Distributed Computing. Frank Buschmann, Kevlin Henney, Douglas C. Schmidt. John Wiley
& Sons, Ltd. (2007).
POSA5 – Pattern Oriented Software Architecture Volume 5: On Patterns and Pattern
Languages. Frank Buschmann, Kevlin Henney, Douglas C. Schmidt. John Wiley & Sons,
Ltd. (2007).
SAHP – Software Architecture: The Hard Parts: Modern Trade-Off Analyses for Distributed
Architectures. Neal Ford, Mark Richards, Pramod Sadalage, and Zhamak Dehghani. O’Reilly
Media, Inc. (2021).
SAP – Software Architecture Patterns. Mark Richards. O’Reilly Media, Inc. (2015). (All of the
architectures referenced here are in [FSA] as well, but [SAP] is free)
   Appendix C. Copyright.
   Attribution 4.0 International
    By exercising the Licensed Rights (defined below), You accept and agree to be bound by
the terms and conditions of this Creative Commons Attribution 4.0 International Public
License ("Public License"). To the extent this Public License may be interpreted as a
contract, You are granted the Licensed Rights in consideration of Your acceptance of these
terms and conditions, and the Licensor grants You such rights in consideration of benefits
the Licensor receives from making the Licensed Material available under these terms and
conditions.

   Section 1 – Definitions.
    Adapted Material means material subject to Copyright and Similar Rights that is derived
from or based upon the Licensed Material and in which the Licensed Material is translated,
altered, arranged, transformed, or otherwise modified in a manner requiring permission
under the Copyright and Similar Rights held by the Licensor. For purposes of this Public
License, where the Licensed Material is a musical work, performance, or sound recording,
Adapted Material is always produced where the Licensed Material is synched in timed
relation with a moving image.
    Adapter's License means the license You apply to Your Copyright and Similar Rights in
Your contributions to Adapted Material in accordance with the terms and conditions of this
Public License.
    Copyright and Similar Rights means copyright and/or similar rights closely related to
copyright including, without limitation, performance, broadcast, sound recording, and Sui
Generis Database Rights, without regard to how the rights are labeled or categorized. For
purposes of this Public License, the rights specified in Section 2(b)(1)-(2) are not Copyright
and Similar Rights.
    Effective Technological Measures means those measures that, in the absence of proper
authority, may not be circumvented under laws fulfilling obligations under Article 11 of the
WIPO Copyright Treaty adopted on December 20, 1996, and/or similar international
agreements.
    Exceptions and Limitations means fair use, fair dealing, and/or any other exception or
limitation to Copyright and Similar Rights that applies to Your use of the Licensed Material.
    Licensed Material means the artistic or literary work, database, or other material to which
the Licensor applied this Public License.
    Licensed Rights means the rights granted to You subject to the terms and conditions of
this Public License, which are limited to all Copyright and Similar Rights that apply to Your
use of the Licensed Material and that the Licensor has authority to license.
    Licensor means the individual(s) or entity(ies) granting rights under this Public License.
    Share means to provide material to the public by any means or process that requires
permission under the Licensed Rights, such as reproduction, public display, public
performance, distribution, dissemination, communication, or importation, and to make
material available to the public including in ways that members of the public may access the
material from a place and at a time individually chosen by them.
    Sui Generis Database Rights means rights other than copyright resulting from Directive
96/9/EC of the European Parliament and of the Council of 11 March 1996 on the legal
protection of databases, as amended and/or succeeded, as well as other essentially
equivalent rights anywhere in the world.
    You means the individual or entity exercising the Licensed Rights under this Public
License. Your has a corresponding meaning.

   Section 2 – Scope.
    License grant .
    -- Subject to the terms and conditions of this Public License, the Licensor hereby grants
You a worldwide, royalty-free, non-sublicensable, non-exclusive, irrevocable license to
exercise the Licensed Rights in the Licensed Material to:
    -- -- reproduce and Share the Licensed Material, in whole or in part; and
    -- -- produce, reproduce, and Share Adapted Material.
    -- Exceptions and Limitations . For the avoidance of doubt, where Exceptions and
Limitations apply to Your use, this Public License does not apply, and You do not need to
comply with its terms and conditions.
    -- Term . The term of this Public License is specified in Section 6(a) .
    -- Media and formats; technical modifications allowed . The Licensor authorizes You to
exercise the Licensed Rights in all media and formats whether now known or hereafter
created, and to make technical modifications necessary to do so. The Licensor waives
and/or agrees not to assert any right or authority to forbid You from making technical
modifications necessary to exercise the Licensed Rights, including technical modifications
necessary to circumvent Effective Technological Measures. For purposes of this Public
License, simply making modifications authorized by this Section 2(a)(4) never produces
Adapted Material.
    -- Downstream recipients .
    -- -- Offer from the Licensor – Licensed Material . Every recipient of the Licensed
Material automatically receives an offer from the Licensor to exercise the Licensed Rights
under the terms and conditions of this Public License.
    -- -- No downstream restrictions . You may not offer or impose any additional or different
terms or conditions on, or apply any Effective Technological Measures to, the Licensed
Material if doing so restricts exercise of the Licensed Rights by any recipient of the Licensed
Material.
    -- No endorsement . Nothing in this Public License constitutes or may be construed as
permission to assert or imply that You are, or that Your use of the Licensed Material is,
connected with, or sponsored, endorsed, or granted official status by, the Licensor or others
designated to receive attribution as provided in Section 3(a)(1)(A)(i) .
    Other rights .
    -- Moral rights, such as the right of integrity, are not licensed under this Public License,
nor are publicity, privacy, and/or other similar personality rights; however, to the extent
possible, the Licensor waives and/or agrees not to assert any such rights held by the
Licensor to the limited extent necessary to allow You to exercise the Licensed Rights, but not
otherwise.
    -- Patent and trademark rights are not licensed under this Public License.
    -- To the extent possible, the Licensor waives any right to collect royalties from You for
the exercise of the Licensed Rights, whether directly or through a collecting society under
any voluntary or waivable statutory or compulsory licensing scheme. In all other cases the
Licensor expressly reserves any right to collect such royalties.

   Section 3 – License Conditions.
    Your exercise of the Licensed Rights is expressly made subject to the following
conditions.
    Attribution .
     -- If You Share the Licensed Material (including in modified form), You must:
     -- -- retain the following if it is supplied by the Licensor with the Licensed Material:
     -- -- -- identification of the creator(s) of the Licensed Material and any others
designated to receive attribution, in any reasonable manner requested by the Licensor
(including by pseudonym if designated);
     -- -- -- a copyright notice;
     -- -- -- a notice that refers to this Public License;
     -- -- -- a notice that refers to the disclaimer of warranties;
     -- -- -- a URI or hyperlink to the Licensed Material to the extent reasonably practicable;
     -- -- indicate if You modified the Licensed Material and retain an indication of any
previous modifications; and
     -- -- indicate the Licensed Material is licensed under this Public License, and include the
text of, or the URI or hyperlink to, this Public License.
     -- You may satisfy the conditions in Section 3(a)(1) in any reasonable manner based on
the medium, means, and context in which You Share the Licensed Material. For example, it
may be reasonable to satisfy the conditions by providing a URI or hyperlink to a resource
that includes the required information.
     -- If requested by the Licensor, You must remove any of the information required by
Section 3(a)(1)(A) to the extent reasonably practicable.
     -- If You Share Adapted Material You produce, the Adapter's License You apply must not
prevent recipients of the Adapted Material from complying with this Public License.

   Section 4 – Sui Generis Database Rights.
    Where the Licensed Rights include Sui Generis Database Rights that apply to Your use
of the Licensed Material:
    for the avoidance of doubt, Section 2(a)(1) grants You the right to extract, reuse,
reproduce, and Share all or a substantial portion of the contents of the database;
    if You include all or a substantial portion of the database contents in a database in which
You have Sui Generis Database Rights, then the database in which You have Sui Generis
Database Rights (but not its individual contents) is Adapted Material; and
    You must comply with the conditions in Section 3(a) if You Share all or a substantial
portion of the contents of the database.
    For the avoidance of doubt, this Section 4 supplements and does not replace Your
obligations under this Public License where the Licensed Rights include other Copyright and
Similar Rights.
    Section 5 – Disclaimer of Warranties and Limitation of Liability.
    Unless otherwise separately undertaken by the Licensor, to the extent possible, the
Licensor offers the Licensed Material as-is and as-available, and makes no representations
or warranties of any kind concerning the Licensed Material, whether express, implied,
statutory, or other. This includes, without limitation, warranties of title, merchantability, fitness
for a particular purpose, non-infringement, absence of latent or other defects, accuracy, or
the presence or absence of errors, whether or not known or discoverable. Where disclaimers
of warranties are not allowed in full or in part, this disclaimer may not apply to You.
    To the extent possible, in no event will the Licensor be liable to You on any legal theory
(including, without limitation, negligence) or otherwise for any direct, special, indirect,
incidental, consequential, punitive, exemplary, or other losses, costs, expenses, or damages
arising out of this Public License or use of the Licensed Material, even if the Licensor has
been advised of the possibility of such losses, costs, expenses, or damages. Where a
limitation of liability is not allowed in full or in part, this limitation may not apply to You.
    The disclaimer of warranties and limitation of liability provided above shall be interpreted
in a manner that, to the extent possible, most closely approximates an absolute disclaimer
and waiver of all liability.

    Section 6 – Term and Termination.
    This Public License applies for the term of the Copyright and Similar Rights licensed
here. However, if You fail to comply with this Public License, then Your rights under this
Public License terminate automatically.
    Where Your right to use the Licensed Material has terminated under Section 6(a), it
reinstates:
    -- automatically as of the date the violation is cured, provided it is cured within 30 days
of Your discovery of the violation; or
    -- upon express reinstatement by the Licensor.
    For the avoidance of doubt, this Section 6(b) does not affect any right the Licensor may
have to seek remedies for Your violations of this Public License.
    For the avoidance of doubt, the Licensor may also offer the Licensed Material under
separate terms or conditions or stop distributing the Licensed Material at any time; however,
doing so will not terminate this Public License.
    Sections 1 , 5 , 6 , 7 , and 8 survive termination of this Public License.

    Section 7 – Other Terms and Conditions.
    The Licensor shall not be bound by any additional or different terms or conditions
communicated by You unless expressly agreed.
    Any arrangements, understandings, or agreements regarding the Licensed Material not
stated herein are separate from and independent of the terms and conditions of this Public
License.
   Section 8 – Interpretation.
    For the avoidance of doubt, this Public License does not, and shall not be interpreted to,
reduce, limit, restrict, or impose conditions on any use of the Licensed Material that could
lawfully be made without permission under this Public License.
    To the extent possible, if any provision of this Public License is deemed unenforceable, it
shall be automatically reformed to the minimum extent necessary to make it enforceable. If
the provision cannot be reformed, it shall be severed from this Public License without
affecting the enforceability of the remaining terms and conditions.
    No term or condition of this Public License will be waived and no failure to comply
consented to unless expressly agreed to by the Licensor.
    Nothing in this Public License constitutes or may be interpreted as a limitation upon, or
waiver of, any privileges and immunities that apply to the Licensor or You, including from the
legal processes of any jurisdiction or authority.
  Appendix D. Disclaimer.
   THIS BOOK IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
“AS IS” AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTY OF FITNESS FOR A PARTICULAR PURPOSE
ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDERS OR
CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO,
FAILING AN INTERVIEW, BEING RIDICULED, OR LOSING YOUR JOB) ARISING IN ANY
WAY OUT OF THE USE OF THIS BOOK, EVEN IF ADVISED OF THE POSSIBILITY OF
SUCH DAMAGE.
   Appendix E. Evolutions of architectures.
    This appendix details dozens of evolutions of metapatterns to show how they connect
together. The evolutions probably have practical value through listing prerequisites, benefits,
and drawbacks, but I am not sure that many readers will get through them without becoming
bored to death. The metapattern chapters in the main parts of the book include abridged
versions of the sections below.
    Duplicate and similar evolutions are omitted, and I did not write any evolutions for
fragmented metapatterns as you should be able to infer them on your own after having read
the book. Furthermore, for some reason I don’t know of any evolutions for the
implementation metapatterns, except for those that re-integrate the custom parts of the
system into its core, mostly to improve the system’s performance. However, such evolutions
are trivial, thus omitted.


   Evolutions of a Monolith that lead to Shards
    One of the main drawbacks of the monolithic architecture is its lack of scalability – a
single running instance of your system may not be enough to serve all its clients no matter
how many resources you add in. If that is the case, you should consider Shards – multiple
instances of a monolith. There are following options:
    ●​ Self-managed Shards – each instance owns a part of the system’s data and may
        communicate with every other instance (forming a Mesh).
    ●​ Shards with a Sharding Proxy – each instance owns a part of the system’s data and
        relies on the external component to choose the right shard for the client.
    ●​ A Pool of stateless instances with a Load Balancer and a Shared Database – any
        instance can process any request, but the database limits the throughput.
    ●​ A stateful instance per client with an external persistent storage – each instance
        owns the data related to its client and runs in a virtual environment (i.e. web browser
        or an actor framework).


   Implement a Mesh of self-managed shards




   Patterns: Sharding (Shards), Mesh.
   Goal: scale a low-latency application with weakly coupled data.
   Prerequisite: the application’s data can be split into semi-independent parts.
    It is possible to run several instances of an application (shards), with each instance
owning a part of the data. For example, a chat may deploy 16 servers, each responsible for
a subset of users whose hashed names end in specific 4 bits (0 to 15). However, some
scenarios (e.g. renaming a user or adding a contact) may require the shards to
intercommunicate. And the more coupled the shards become, the more complex a mesh
engine is required to support their interactions, up to implementing distributed transactions,
at which point you will have written a distributed database.
    Pros:
    ●​ The system scales to a predefined number of instances.
    ●​ Perfect fault tolerance if replication and error recovery are implemented.
    ●​ Latency is kept low.
    Cons:
    ●​ Direct communication between the shards (the mesh engine logic) is likely to be quite
         complex.
    ●​ Intershard transactions are slow and/or complicated and may corrupt the data if
         undertested.
    ●​ A client must know which shard owns its data to benefit from low latency. An
         Ambassador Sharding Proxy may be used on the client’s side.


   Split the data into isolated shards and add a Sharding Proxy




    Patterns: Sharding (Shards), Sharding Proxy (Proxy), Layers.
    Goal: scale an application with sliceable data.
    Prerequisite: the application’s data can be sliced into independent, self-sufficient parts.
    If all the data a user operates on, directly or indirectly, is never accessed by other users,
then multiple independent instances (shards) of the application can be deployed, each
owning an instance of a database with data for a subset of the system’s users. A special
kind of Proxy, called Sharding Proxy, redirects a user request to a shard that has the user’s
data.
    Pros:
    ●​ Perfect static (predefined number of instances) scalability.
    ●​ Failure of one shard does not affect the users of the other shards.
    ●​ Canary Release is supported.
    Cons:
   ●​ The Sharding Proxy is a single point of failure unless replicated, and it also increases
      latency unless deployed as an Ambassador.


   Separate the data layer and add a Load Balancer




    Patterns: Pool (Shards), Shared Repository, Load Balancer (Proxy), Layers.
    Goal: achieve limited scalability and elasticity with little effort.
    Prerequisite: the persistent data is of manageable size.
    As data moves into a dedicated layer (Shared Database or Shared File System), the
application becomes stateless and instances of it can be created and destroyed dynamically
depending on the system’s load. However, the Shared Repository becomes the system’s
bottleneck unless Space-Based Architecture is used.
    Pros:
    ●​ Easy to implement.
    ●​ Dynamic scalability.
    ●​ Failure of a single instance only affects a few users transiently.
    ●​ Canary Release is supported.
    Cons:
    ●​ The database limits the system’s scalability and performance.
    ●​ The Load Balancer and Shared Repository increase latency and are single points of
       failure.


   Dedicate an instance to each client
    Patterns: Create on Demand (Shards), Shared Repository, Virtualizer (Microkernel),
Layers.
    Goal: very low latency, dynamic scalability, and failure isolation.
    Prerequisite: each client’s data is small and independent of other clients.
    Each client gets an instance of the application which preloads their data into memory.
This way all the data is instantly accessible and a processing fault associated with one client
never affects the other clients. As systems tend to have thousands to millions of clients, it is
inefficient to spawn a process per client. Instead, more lightweight entities are used: a web
app in a browser or an actor in a distributed framework.
    Pros:
    ●​ Nearly perfect dynamic scalability (limited by the persistence layer).
    ●​ Good latency as everything happens in memory.
    ●​ Fault isolation is one of the features of distributed frameworks.
    ●​ The frameworks are available out of the box.
    Cons:
    ●​ Virtualization frameworks tend to introduce a performance penalty.
    ●​ You may need to learn an uncommon technology.
    ●​ Scalability and performance are still limited by the shared persistence layer.


   Further steps
   In most cases sharding does not change much inside the application, thus the common
evolutions for Monolith (to Layers, Services, and Pipeline) remain applicable after sharding.
We’ll focus on the scalability of the resulting architectures:
   ●​ Layers can be scaled (often to a dramatic extent) and deployed individually, as
        exemplified by the Three-Tier Architecture.
   ●​ Services allow for subdomains to scale independently with the help of Load
        Balancers or a Middleware. They also improve performance of the data storage as
        each service uses its own database which is often chosen to best fit its specific
        needs.
   ●​ Granular scaling also applies to Pipelines, but in many cases it does not make much
        sense because pipeline components tend to be lightweight and stateless, making it
        easy to scale the pipeline as a whole.




   A few specific evolutions of Shards deal with the drawbacks:
   ●​ Space-Based Architecture reimplements Shared Repository with a Mesh. Its main
       goal is to make the data layer dynamically scalable, but the results are limited by the
       CAP theorem thus, depending on the mode of action, it can either provide very high
       performance with no consistency guarantees for a small dataset, or reasonable
      performance for a huge dataset. It blends the best features of stateful Shards and
      Shared Database (being an option for either pattern to evolve to) but may be quite
      expensive to run and lacks support for analytical queries.
   ●​ Orchestrator, a mirror image of Shared Database, is another option for implementing
      use cases that deal with data of multiple shards without the need for the shards to
      intercommunicate. Stateless Orchestrators scale perfectly but may corrupt the data if
      two of them write to an overlapping set of records.




   Evolutions of a Monolith that result in Layers
    Another drawback of Monolith is its … er … monolithism. The entire application exposes
a single set of qualities and all its parts (if they ever emerge) are deployed together.
However, life awards flexibility: parts of a system may benefit from being written in varying
languages and styles, and deployed with different frequency and amount of testing,
sometimes to specific hardware or end users’ devices. They may need to vary in security
and scalability as well. Enter Layers – the subdivision by the level of abstractness:
    ●​ Most Monoliths can be divided into three or four layers.
    ●​ It is common to see the database separated from the main application.
    ●​ Proxies (e.g. Firewall, Cache, and Reverse Proxy) are common additions to the
       system.
    ●​ An Orchestrator adds a layer of indirection to simplify the system’s API for its clients.


   Divide into Layers




   Patterns: Layers.
   Goal: let parts of the system vary in qualities, improve the structure of the code.
   Prerequisite: there is a natural way to separate the high-level logic from the low level
implementation details and dependencies.
    Most systems apply layering by default as it grants a lot of flexibility at very little cost.
Common sets of layers are: UI, tasks (orchestration), domain (detailed business rules) and
infrastructure (database and libraries) or frontend, backend and data.
    Pros:
    ●​ It is a natural way to specialize and decouple two or three development teams.
    ●​ The layers may vary in virtually any quality:
        ○​ They are deployed and scaled independently.
        ○​ They may run on different hardware, including client devices.
        ○​ They may vary in programming language, paradigm, and release cycle.
    ●​ Most changes are isolated to a single layer.
    ●​ Layering opens a way to many evolutions of the system.
    ●​ The code becomes easier to read.
    Cons:
    ●​ Dividing an existing application into Layers may take some effort.
    ●​ There is a small performance penalty.


   Use a database




   Patterns: Layers, Shared Database (Shared Repository).
   Goal: avoid implementing a database.
   Prerequisite: the system needs to query (and maybe also edit) a large amount of data.
   A database is non-trivial to implement. While ordinary files are good for small volumes of
data, as your needs grow so needs to grow your technology. Deploy a database.
   Pros:
   ●​ A well-known database is sure to be more reliable than any in-house implementation.
   ●​ Many databases provide heavily optimized algorithms for querying data.
   ●​ You can choose specific hardware to deploy the database to.
   ●​ Your (now stateless) application will be easy to scale.
   Cons:
   ●​ Databases are complex and require fine-tuning.
   ●​ You cannot adapt the database engine to your evolving needs.
   ●​ Most databases do not scale.
   ●​ You are stepping right into vendor lock-in.
   Further steps:
   ●​ Deploy multiple instances of your application behind a Load Balancer.
   ●​ Continue the transition to Layers by separating the high-level and low-level business
       logic.
   ●​ Polyglot Persistence improves performance of the data layer.
   ●​ CQRS handles read and write requests in separate services.
   ●​ Space-Based Architecture has low latency and allows for dynamic scalability of the
      whole system, including the data layer.
   ●​ Hexagonal Architecture will allow you to switch to another database in the future.


   Add a Proxy




    Patterns: Layers, Proxy.
    Goal: avoid implementing generic functionality.
    Prerequisite: Your system serves clients (as opposed to controlling hardware).
    A Proxy is placed between your system and its clients to provide generic functionality
that otherwise would have to be implemented by the system. The kinds of Proxy to use with
Monolith are: Firewall, Cache, Reverse Proxy, and Adapter. Multiple Proxies can be
deployed.
    Pros:
    ●​ You save some time (and money) on development.
    ●​ A well-known Proxy is likely to be more secure and reliable than an in-house
        implementation.
    ●​ You can choose the hardware to deploy the Proxy to.
    Cons:
    ●​ Latency degrades, except for Response Cache where it depends on frequency of
        identical requests.
    ●​ The Proxy may fail, which increases the chance of total failure of your system.
    ●​ Beware of vendor lock-in.
    Further steps:
    ●​ Another kind of Proxy may be added.
    ●​ Some systems employ a Proxy per client, leading to Backends for Frontends.
   Add an Orchestrator




    Patterns: Layers, Orchestrator.
    Goal: provide a high-level public API with improved developer experience and
performance.
    Prerequisite: the API of your system is fine-grained and there are common use cases
which repeat certain sequences of calls to your API.
    A well-designed Orchestrator should provide a high-level API which is intuitive, easy to
use, and coarse-grained to minimize the number of interactions between the system and its
clients. An old way to access the original system’s API may still be maintained for
uncommon use cases or legacy client applications (open orchestration). As a matter of fact,
you program the common application logic on behalf of your clients.
    Pros:
    ●​ Client applications become easier to write.
    ●​ Latency improves.
    Cons:
    ●​ You get yet another moving part to design, test, deploy, and observe; and lots of
        design meetings between the development teams for a bonus.
    ●​ The new coarse-grained interface will likely be less powerful than the original one.
    Further steps:
    ●​ Backends for Frontends use an Orchestrator per client type.


   Further steps
   Applying one of the evolutions discussed above does not prevent you from following
another one of them, or even the same one for a second time:
   ●​ A layer can sometimes be split into two layers.
   ●​ A database can be added.
   ●​ Multiple kinds of Proxies are OK.
   ●​ If you don’t have an orchestration layer yet, you may add one.
   Those were evolutions from Layers to Layers.
Another set of evolutions stems from splitting one or more layers into Services:
●​ Splitting a Proxy and/or Orchestrator yields Backends for Frontends where requests
   from each kind of client are processed by a dedicated component.
●​ Splitting the layer with the main business logic results in Services, possibly
   augmented with layers of Middleware, Shared Database, Proxies and/or
   Orchestrator. If all the other layers beside the business logic layer remain monolithic,
   it is a Sandwich.
●​ Splitting the database layer leads to Polyglot Persistence with specialized storages.
●​ If all the layers share the domain dimension and are split along it, Layered Services
   (or its subtype CQRS) emerge.
●​ If each layer is split along its own domain, the system follows Service-Oriented
   Architecture that is built around component reuse.
●​ Finally, some domains support Hierarchy – a tree-like architecture where each layer
   takes a share of the system’s functionality.
   In addition,
   ●​ Distributed systems usually allow for the scaling of one or more layers.
   ●​ A layer may employ Plugins for better customizability.
   ●​ The UI and infrastructure layers may be split and abstracted according to the rules of
       Hexagonal Architecture (or its subtype Separated Presentation).
   ●​ The system can often be extended with Scripts, resulting in a kind of Microkernel.




   Evolutions of a Monolith that make Services
    The final major drawback of Monolith is the cohesiveness of its code. The rapid start of
development begets a major obstacle for project growth: every developer needs to know the
entire codebase to be productive, and changes made by individual developers overlap and
may break each other. Such distress is usually solved by dividing the project into
components along subdomain boundaries (which tend to match bounded contexts [DDD]).
However, that requires a lot of work, and good boundaries and APIs are hard to design.
Thus many organizations prefer a slower iterative transition.
    ●​ A Monolith can be split into Services right away.
    ●​ Or only the new features may be added as new services.
    ●​ Or the weakly coupled parts of existing functionality may be separated, one at a time.
    ●​ Some domains allow for sequential data processing best described by Pipelines.
   Divide into Services




    Patterns: Services.
    Goal: facilitate development by multiple teams, improve the code, and decouple the
qualities of subdomains.
    Prerequisite: there is a natural way to split the business logic into loosely coupled
subdomains, and the subdomain boundaries are sure to never change in the future.
    Splitting a Monolith into Services by subdomain is risky in the early stages of a project
while the domain understanding is evolving (in-process modules are less risky but provide
fewer benefits). However, this is the way to go as soon as the codebase becomes unwieldy
due to its size.
    Pros:
    ●​ Supports multiple, relatively independent and specialized development teams.
    ●​ Lowers the penalty imposed by the project’s size and complexity on the velocity of
        development and product quality.
    ●​ Each team may choose the best fitting technologies for its component.
    ●​ The services can differ in their qualities.
    ●​ Flexible deployment and scaling.
    ●​ A certain degree of error tolerance for asynchronous systems.
    Cons:
    ●​ It takes a lot of work to split a Monolith.
    ●​ Any future changes to the overall structure of the domain will be hard to implement.
    ●​ Sharing data between services is complicated and error-prone.
    ●​ System-wide use cases are hard to understand and debug.
    ●​ There is a moderate performance penalty for system-wide use cases.


   Add or split a service




   Patterns: Services.
   Goal: stop digging, get some work for novices who don’t know the entire project.
   Prerequisite: the new functionality you are adding or the part you are splitting is weakly
coupled to the bulk of the existing Monolith.
    If your Monolith is already hard to manage, but a new functionality is needed, you can try
dedicating a separate service to the new feature(s). This way the Monolith does not become
larger – it is even possible that you will move a part of its code to the newly established
service.
    If you are not adding a new feature but need to change an old one – use the chance to
make the existing Monolith smaller by first separating the functionality which you are going to
change from its bulk. At the very minimum this two-step process lowers the probability of
breaking something unrelated to the required changes of behavior.
    Pros:
    ●​ The legacy code does not increase in size and complexity.
    ●​ The new service is transferred to a dedicated team which does not need to know the
        legacy system or use the old technologies.
    ●​ The new service can be experimented with and even rewritten from scratch.
    ●​ The likely faults of the new service won’t crash the main application.
    ●​ The new service can be tested and deployed in isolation.
    ●​ The new service can be scaled independently.
    Cons:
    ●​ The new service will have a hard time sharing data or code with the main application.
    ●​ Use cases that involve both the new service and the old application are hard to
        debug.
    ●​ There is a moderate performance penalty for using the service.
    Further steps:
    ●​ Continue disassembling the Monolith.


   Divide into a Pipeline




    Patterns: Pipeline (Services).
    Goal: decrease the complexity of the code, make it easy to experiment with the steps of
data processing, and distribute the task over multiple CPU cores, processors, or computers.
    Prerequisite: the domain can be represented as a sequence of coarse-grained data
processing steps.
    If you can treat your application as a chain of independent steps that transform the input
data, you can rely on the OS to schedule them, and you can also dedicate a development
team to each of the steps. This is the default solution for a system that processes a stream
of a single type of data (video, audio, or measurements). It has excellent flexibility.
    Pros:
    ●​ Nearly abolishes the influence of the project size on development velocity.
    ●​ The project’s teams become almost independent.
    ●​ Flexible deployment and scaling.
    ●​ Naturally supports event replay for reproducing bugs, testing, or benchmarking
        individual components.
   ●​ It is possible to have multiple implementations for each of the steps of data
      processing.
   ●​ Does not require any manual scheduling or thread synchronization.
   Cons:
   ●​ Latency may skyrocket.
   ●​ As the number of supported scenarios grows, so does the number of components
      and pipelines. Soon there’ll be nobody who understands the system as a whole.


   Further steps
   As your knowledge of the domain and your business requirements change, you may
need to move some functionality between the services to keep them loosely coupled.
Sometimes you have to merge two or three services together. So it goes.

   Systems of Services or Pipelines are quite often extended with special kinds of layers:
   ●​ Middleware takes care of deployment, intercommunication, and scaling of services.
   ●​ Shared Repository lets services operate on and communicate through shared data.
   ●​ Proxies are ready-to-use components that add generic functionality to the system.
   ●​ Orchestrator encapsulates use cases that involve multiple services, so that the
      services don’t need to know about each other.
  Each service, being a smaller Monolith, may evolve on its own. Most of the evolutions of
Monolith are applicable. The most common examples include:
  ●​ Scaled (Sharded) Service with a Load Balancer and Shared Database to support
       high load.
  ●​ Layered Service to improve the code structure and decouple the deployment of parts
       of the service.
  ●​ Cell (Service of Services) to involve multiple teams and technologies within a single
       subdomain.
  ●​ Hexagonal Service to escape vendor lock-in.




   Evolutions of a Monolith that rely on Plugins
   The last group of evolutions which we will review does not really change the monolithic
nature of the application. Instead, its goal is to improve the customizability of the Monolith:
   ●​ Vanilla Plugins are the most direct approach which relies on tailorable bits of logic.
   ●​ Hexagonal Architecture is a subtype of Plugins which is all about isolating the main
       code from any third-party components which it uses.
   ●​ Scripts is a kind of Microkernel – yet another subtype of Plugins – which gives users
       of the system full control over its behavior.


   Support plugins




   Patterns: Plugins.
   Goal: simplify the customization of the application’s behavior.
   Prerequisite: several aspects need to vary from customer to customer.
   Plugins create points of access to the system that allow engineers to collect data and
govern select aspects of the system’s behavior without having to learn the system’s
implementation.
   Pros:
   ●​ The system’s behavior can be modified by internal and external programmers who
      don’t know its internal details.
   ●​ Customized versions become much easier to release and support.
   Cons:
   ●​ Extensive changes in the code may be required to expose the tunable aspects of the
      system.
   ●​ Testability becomes poor because of the large number of possible variants.
   ●​ Performance is likely to degrade.


   Isolate dependencies with Hexagonal Architecture




    Patterns: Hexagonal Architecture (Plugins).
    Goal: isolate the business logic from its external dependencies.
    Prerequisite: there are third-party or frequently changing components in the system.
    The main business logic will communicate with any external component through an API
or SPI defined in the terms of the business logic itself. This way it will not depend on
anything at all, and any component will be replaceable with another implementation or a
stub/mock.
    Pros:
    ●​ Vendor lock-in is ruled out.
    ●​ A component may be replaced through to the very end of the system’s life cycle.
    ●​ Stubs and mocks are supported for testing and local or early development.
    ●​ It is possible to provide multiple implementations of a component.
    Cons:
    ●​ Some extra effort is required to define and use the interfaces.
    ●​ There is performance degradation, mostly due to lost optimization opportunities.
   Add an Interpreter (support Scripts)




    Patterns: Scripts aka Interpreter (Microkernel (Plugins)).
    Goal: allow the system’s users to implement their own business logic.
    Prerequisite: the domain is representable in high-level terms.
    Interpreter lets the users develop high-level business logic from scratch by programming
interactions of pre-defined building blocks, which are implemented in the core of the system.
That provides unparalleled flexibility at the cost of degraded performance and design
complexity.
    Pros:
    ●​ Perfect flexibility and customizability for every user.
    ●​ The high-level business logic is written in high-level terms, making it fast to develop
        and easy to grasp.
    Cons:
    ●​ Requires much effort to design correctly.
    ●​ There may be a heavy performance penalty if the API is overly fine-grained.
    ●​ Testability may be an issue.


   Evolutions of Shards that share data
    One issue peculiar to Shards is that of coordinating the instances deployed, especially if
their data become coupled. The most direct solution is to let the instances operate a
component that wraps the shared data:
    ●​ If the whole dataset needs to be shared, it can be extracted into a Shared Repository
       layer.
    ●​ If data collisions are tolerated, Space-Based Architecture promises low latency and
       dynamic scalability.
    ●​ If a part of the system’s data becomes coupled, only that part can be moved to a
       Shared Repository, causing each instance to manage two data stores: private and
       shared.
    ●​ Another option is to split out a service to own the coupled data and always deploy it
       as a single instance. The remaining parts of the system become coupled to that
       service, not to each other.
   Move all the data to a Shared Repository




    Patterns: Pool (Shards), Shared Database (Shared Repository), Load Balancer (Proxy),
Layers.
    Goal: don’t struggle against the coupling of the shards, keep it simple and stupid.
    Prerequisite: the system is not under pressure for data size or latency (which can be
addressed by the further evolutions).
    In case a shard needs to access data owned by any other shard, the prerequisite of the
independence of shards starts to fall apart. Grab all the data of all the shards and push it into
a Shared Database, if you can (there may be too much data or the database access may be
too slow). As all the shards become identical, you’ll likely add a Load Balancer.
    Pros:
    ●​ You can choose one of the many specialized databases available.
    ●​ The stateless instances of the main application become dynamically scalable.
    ●​ Failure of a single instance affects a few users for a short time.
    ●​ Canary Release is supported.
    Cons:
    ●​ The database limits the system’s scalability and performance.
    ●​ The Load Balancer and Shared Database increase latency and are single points of
        failure.
    Further steps:
    ●​ Hexagonal Architecture will let you change your database in the future.
    ●​ Space-Based Architecture decreases latency by co-locating subsets of the data and
        the instances of your application.
    ●​ Polyglot Persistence uses multiple specialized databases, often discerning between
        commands and queries. That may greatly relieve the primary (write) database.
    ●​ CQRS goes even further by processing read and write requests with dedicated
        services.
   Use Space-Based Architecture




    Patterns: Space-Based Architecture (Mesh, Shared Repository), Shards, Layers.
    Goal: don’t struggle against the coupling between the shards, maintain high
performance.
    Prerequisite: data collisions are acceptable.
    Space-Based Architecture is a Mesh of nodes which comprise the application and a
cached subset of the system’s data. A node broadcasts any changes to its data to other
nodes, and it may request any data that it needs from the other nodes. Collectively, the
nodes of the Mesh keep the entire system’s data cached in memory.
    Though Space-Based Architecture may provide several modes of action, including single
write / multiple read replicas, it is most efficient when there is no write synchronization
between its nodes, in which case data consistency is sacrificed for performance and
scalability.
    Pros:
    ●​ Unlimited dynamic scalability.
    ●​ Off-the-shelf solutions are available.
    ●​ Failure of a single instance affects few users.
    Cons:
    ●​ Choose one: data collisions or mediocre performance.
    ●​ Low latency is supported only for datasets that fit in memory of a single node.
    ●​ High operational costs because the nodes exchange huge amounts of data.
    ●​ No support for analytical queries.


   Use a Shared Repository for the coupled subset of data




   Patterns: Shards, Private and Shared Databases (Polyglot Persistence), Shared
Database (Shared Repository), Layers.
   Goal: solve the coupling between shards without losing performance.
   Prerequisite: the shards are coupled through a small subset of data.
   If a subset of the data is accessed by all the shards, that subset can be moved into a
dedicated database, which is likely to be fast if only because it is small. Using a distributed
database that keeps its data synchronized among all the shards may be even faster.
   This approach resembles Shared Kernel [DDD].
   Pros:
   ●​ You can choose one of the many specialized databases available.
   Cons:
   ●​ The Shared Database increases latency and is the single point of failure.


   Split a service with the coupled data




    Patterns: Services, Shards.
    Goal: solve the coupling between the shards in an honorable way.
    Prerequisite: the part of the domain which causes coupling between the shards is weakly
coupled to the remaining domain.
    If a part of the domain is too cohesive to be sharded, we can often extract it from the
main application into a dedicated service. That way the main application remains sharded
while the new service exists as a single instance. In rare cases there is a chance to re-shard
the new service with a sharding key which is different from the one used for sharding the
main application.
    This approach resembles Shared Kernel [DDD].
    Pros:
    ●​ The main code should become a little bit simpler.
    ●​ The new service can be given to a new team.
    ●​ The new service may choose a database which best fits its needs.
    Cons:
    ●​ Now it’s hard to share data between the new service and the main application.
    ●​ Scenarios that use the new service are harder to debug.
    ●​ There is a moderate performance penalty for using the extra service.


   Evolutions of Shards that share logic
   Other cases are better solved by extracting the logic that manipulates multiple shards:
   ●​ Splitting a service (as discussed above) yields a component that represents both
      shared data and shared logic.
   ●​ Adding a Middleware lets the shards communicate with each other without keeping
      direct connections. It also may do housekeeping: error recovery, replication, and
      scaling.
   ●​ A Sharding Proxy hides the existence of the shards from clients.
   ●​ An Orchestrator calls (or messages) multiple shards to serve a user request. That
      relieves the shards of the need to coordinate their states and actions by themselves.


   Add a Middleware




   Patterns: Shards, Middleware, Layers.
   Goal: simplify the communication between shards, their deployment, and recovery.
   Prerequisite: many shards need to exchange information, some may fail.
   A Middleware transports messages between shards, checks their health, and recovers
ones which have crashed. It may manage data replication and deployment of software
updates as well.
   Pros:
   ●​ The shards become simpler because they don’t need to track each other.
   ●​ Many good third-party implementations are readily available.
   Cons:
   ●​ Performance may degrade.
   ●​ The components of the Middleware are new points of failure.


   Add a Sharding Proxy




   Patterns: Shards, Sharding Proxy (Proxy), Layers.
   Goal: simplify the code on the client side, hide your implementation from clients.
   Prerequisite: each client connects directly to the shard which owns their data.
     The client application may know the address of the shard which serves it and connect to
it without intermediaries. That is the fastest means of communication, but it prevents you
from changing the number of shards or other details of your implementation without updating
all the clients, which may be unachievable. An intermediary may help.
     Pros:
     ●​ Your system becomes isolated from its clients.
     ●​ You can put generic aspects into the Proxy instead of implementing them in the
         shards.
     ●​ Proxies are readily available.
     Cons:
     ●​ The extra network hop increases latency unless you deploy the Sharding Proxy as an
         Ambassador co-located with every client which, however, brings back the issue of
         client software updates.
     ●​ The Sharding Proxy is a single point of failure unless replicated.


   Move the integration logic into an Orchestrator




    Patterns: Shards, Orchestrator, Layers.
    Goal: isolate the shards and eliminate their awareness of each other.
    Prerequisite: the shards are coupled through their high-level logic.
    When a high-level scenario uses multiple shards (Scatter-Gather and MapReduce are
the simplest examples), the way to follow is to extract all such scenarios into a dedicated
stateless component. That makes the shards independent of each other.
    Pros:
    ●​ The shards don’t need to be aware of each other.
    ●​ The high-level logic can be written in a high-level language by a dedicated team.
    ●​ The high-level logic can be deployed independently.
    ●​ The main bulk of the code should become much simpler.
    Cons:
    ●​ Latency will increase.
    ●​ The Orchestrator becomes a single point of failure which has a good chance to
        corrupt your data.
    Further steps:
    ●​ Shard or replicate the Orchestrator to support higher load and to remain online if it
        fails.
    ●​ Persist the Orchestrator (give it a dedicated database) to make sure that it does not
        leave half-committed transactions upon failure.
    ●​ Divide the Orchestrator into Backends for Frontends or a SOA-style layer if you have
        multiple kinds of clients or workflows, respectively.
   Evolutions of Layers that make more layers
   Not all the layered architectures are equally layered. A Monolith with a Proxy or database
has already stepped into the realm of Layers but is still far from reaping all of its benefits. It
may continue its journey in a few ways that were earlier discussed for Monolith:
   ●​ Employing a database (if you don’t use one) lets you rely on a thoroughly optimized
       state-of-the-art subsystem for data processing and storage.
   ●​ Proxies are similarly reusable generic components to be added at will.
   ●​ Implementing an Orchestrator on top of your system may improve the programming
       experience and runtime performance for your clients.




   It is also common to:
   ●​ Segregate the business logic into two layers.


   Split the business logic into two layers




   Patterns: Layers.
   Goal: let parts of the business logic vary in their qualities, improve the structure of the
code.
   Prerequisite: the high-level and low-level parts of the business logic are loosely coupled.
   It is often possible to split a backend into integration (orchestration) and domain layers.
That allows for one team to specialize in customer use cases while the other one delves
deep into the domain knowledge and infrastructure.
   Pros:
   ●​ You get an extra development team.
   ●​ The high-level use cases may be deployed separately from business rules.
   ●​ The layers may diverge in technologies and styles.
   ●​ The code may become less complex.
   Cons:
   ●​ There is a small performance penalty.
   ●​ In-depth debugging becomes harder.


   Evolutions of Layers that help large projects
    The main drawback (and benefit) of Layers is that much or all of the business logic is
kept together in one or two components. That allows for easy debugging and fast
development in the initial stages of the project but slows down and complicates work as the
project grows in size. The only way for a growing project to continue evolving at a
reasonable speed is to subdivide its business logic into several smaller, thus less complex,
components that match subdomains (bounded contexts [DDD]). There are several options
for such a change with their applicability depending on the domain:
    ●​ In a Sandwich the middle layer with the bulk of business logic is divided into
       Services, leaving the upper Orchestrator and lower database layers intact for
       possible future evolutions.
    ●​ Sometimes the business logic can be represented as a set of directed graphs which
       is known as Event-Driven Architecture.
    ●​ If you are lucky, your domain is naturally a Top-Down Hierarchy.


   Divide the domain layer into Services




    Patterns: Sandwich (Layers, Services, Shared Database (Shared Repository),
Orchestrator).
    Goal: make the code simpler and let several teams work on the project efficiently.
    Prerequisite: the low-level business logic comprises loosely coupled subdomains.
    It is very common for a system’s domain to comprise weakly interacting bounded
contexts [DDD]. They are integrated through high-level use cases and/or relations in data.
For such a system it is relatively easy to subdivide the domain logic into Services while
leaving the integration and data layers shared, yielding a Sandwich.
    Pros:
    ●​ You get multiple specialized development teams.
    ●​ The largest and most complex piece of code is split into several smaller components.
    ●​ There is more flexibility with deployment and scaling.
   Cons:
   ●​ Future changes in the overall structure of the domain will be harder to implement.
   ●​ System-wide use cases become somewhat harder to debug as they span over many
      components.
   ●​ Performance will degrade as soon as the Services and their Orchestrator become
      distributed.
   Further steps:
   ●​ Continue by subdividing the Orchestrator and database, turning the system into
      Orchestrated Three-Layered Services.
   ●​ Divide the Orchestrator (by type of client) into Backends for Frontends.
   ●​ Use multiple databases (Polyglot Persistence).
   ●​ Scale well with Space-Based Architecture.


   Build an Event-Driven Architecture over a Shared Database




    Patterns: Event-Driven Architecture (Pipeline (Services)), Shared Database (Shared
Repository).
    Goal: untangle the code, support multiple teams, and improve scalability.
    Prerequisite: the use cases are trivial sequences of loosely coupled, coarse-grained
steps.
    If your system features well-defined and simple workflows for processing every kind of
input request, then it can be divided into several subdomain services, each hosting a few
related steps of multiple use cases. Each service subscribes to inputs from other services
and/or system’s clients and publishes output events.
    Pros:
    ●​ The code is divided into much smaller (and simpler) segments.
    ●​ It is easy to add new steps or use cases as this structure is quite flexible.
    ●​ You open a way to having several almost independent teams, one per service.
    ●​ You can achieve flexible deployment and scaling as the services are stateless, but
        you need to add a Middleware for that.
    ●​ This architecture naturally supports event replay as the means of reproducing bugs
        or testing / benchmarking individual components.
    ●​ There is no need for explicit scheduling or thread synchronization.
    Cons:
    ●​ The system as a whole is hard to debug.
    ●​ You will have to live with high latency.
    ●​ You may end up with too many components which are interconnected in too many
        ways.
   Further steps:
   ●​ Add a Middleware that supports scaling and failure recovery.
   ●​ Split the Shared Database by subdomain, yielding Choreographed Two-Layered
      Services.
   ●​ Scale with Space-Based Architecture.
   ●​ Extract the logic of use cases into an Orchestrator.


   Build a Top-Down Hierarchy




    Patterns: Top-Down Hierarchy (Hierarchy).
    Goal: untangle the code, support multiple teams, and achieve fine-grained scalability.
    Prerequisite: the domain is hierarchical.
    Splitting the lower layers into independent components with identical interfaces simplifies
the managing code and allows the managed components to be deployed, developed, and
run independently of each other. Ideally, the mid-layer components should participate in
decision-making so that the uppermost component is kept relatively simple.
    Pros:
    ●​ Hierarchy is easy to develop and support with multiple teams.
    ●​ Individual components are straightforward to add, modify, or replace.
    ●​ The components scale, deploy, and run independently.
    ●​ The system is quite fault tolerant.
    Cons:
    ●​ It takes time and skill to figure out good interfaces.
    ●​ There are many components to administer.
    ●​ Latency is suboptimal for system-wide use cases.


   Evolutions of Layers to improve performance
    There are several ways to improve the performance of a layered system. One we have
already discussed for Shards:
    ●​ Space-Based Architecture co-locates the data store and business logic and scales
       both dynamically.
   Others are new and thus deserve more attention:
   ●​ Merging several layers improves latency by eliminating the communication overhead.
   ●​ Scaling some of the layers may improve throughput but degrade latency.
   ●​ Polyglot Persistence is the name for using multiple specialized data stores.


   Merge several layers




    Patterns: Layers or Monolith.
    Goal: improve performance.
    Prerequisite: the layers share programming language, hardware setup, and qualities.
    If your system’s development is finished (no changes are expected) and you really need
that extra 5% performance improvement, then you can try merging everything back into a
Monolith or a 3-Tier system (front, back, data).
    Pros:
    ●​ Enables aggressive performance optimizations.
    ●​ The system may become easier to debug.
    Cons:
    ●​ The code is frozen – it will be much harder to evolve.
    ●​ Your teams lose the ability to work independently.
    Further steps:
    ●​ Shard the entire system.


   Scale individual layers




    Patterns: Layers, Shards, often Load Balancer (Proxy).
    Goal: scale the system.
    Prerequisite: some layers are stateless or limited to the data of a single client.
    Multiple instances or layers can be created, with their number and deployment varying
from layer to layer. That may work seamlessly if each instance of the layer which receives an
event which can start a use case knows the instance of the next layer to communicate to.
Otherwise you will need a Load Balancer.
   Pros:
   ●​ Flexible scalability.
   ●​ Better fault tolerance.
   ●​ Co-deployment with clients is possible.
   Cons:
   ●​ More complex operations (more parts to keep an eye on).
   Further steps:
   ●​ Space-Based Architecture scales the data layer.
   ●​ Polyglot Persistence improves performance of the data layer.


   Use multiple databases




    Patterns: Layers, Polyglot Persistence.
    Goal: optimize performance of data processing.
    Prerequisite: there are isolated use cases for or subsets of the data.
    If you have separated commands (write requests) from queries (read requests), you can
serve the queries with read-only replicas of the database while the main database is
reserved for the commands.
    If your types of data or data processing algorithms vary, you may deploy several
specialized databases, each matching some of your needs. That lets you achieve the best
performance in a wide range of cases.
    Pros:
    ●​ The best performance for all the use cases.
    ●​ Specialized data processing algorithms out of the box.
    ●​ Replication may help with error recovery.
    Cons:
    ●​ Someone will need to learn and administer all those databases.
    ●​ Keeping the databases consistent takes effort and the replication delay may
        negatively affect the UX.
    Further steps:
    ●​ Serve the read and write requests with different backends in accordance with
        Command-Query Responsibility Segregation (CQRS).
    ●​ Separate the backend into services which match the already separated databases.
   Evolutions of Layers to gain flexibility
   The last group of evolutions to consider is about making the system more adaptable. We
have already discussed the following evolutions for Monolith:
   ●​ The behavior of the system may be modified through Plugins.
   ●​ Hexagonal Architecture protects the business logic from dependencies on libraries
       and data stores.
   ●​ Scripts allow for customization of the system’s logic on a per client basis.




   There is also a new evolution that modifies the upper (orchestration) layer:
   ●​ The orchestration layer may be split into Backends for Frontends to match the needs
      of several kinds of clients.


   Divide the orchestration layer into Backends for Frontends




   Patterns: Layers, Backends for Frontends aka BFFs.
   Goal: let each kind of client get a dedicated development team.
   Prerequisite: no high-level logic is shared between client types.
   It is possible that your system has different kinds of users, e.g. buyers, sellers, and
admins; or web and mobile applications. It may be easier to support a separate integration
module for each kind of client than to keep all the unrelated code together in a single
integration layer.
    Pros:
    ●​ Each kind of client gets a dedicated team which may choose best fitting technologies.
    ●​ You get rid of the single large codebase of the integration layer.
    Cons:
    ●​ There is no good way to share code between the BFFs (in the naive implementation).
    ●​ There are new components to administer.
    Further steps:
    ●​ Evolve the BFFs through adding a shared layer or Sidecars for the common
        functionality.


   Evolutions of Services that restructure services
   Services work well when each service matches a subdomain and is developed by a
dedicated team. If those premises change, you’ll need to restructure the system:
   ●​ A new feature request may emerge outside of any of the existing subdomains,
       creating a new service.
   ●​ A service may grow too large to be developed by a single team, calling for division.
   ●​ Two services may become so strongly coupled that they fare better when merged
       together.
   ●​ The entire system may need to be glued back into a Monolith if the domain
       knowledge changes or interservice communication strongly degrades performance.
   ●​ Alternatively, coupled services may be clustered into co-deployed Cells to reduce
       operational complexity.


   Add or split a service




     Patterns: Services.
     Goal: get one more team to work on the project, decrease the size of an existing service.
     Prerequisite: there is a loosely coupled (new or existing) subdomain that does not have a
dedicated service (yet).
     If you need to add a new functionality that does not naturally fit into one of the existing
services, you may create a new service and, maybe, get a new team for it.
     If one of your services has grown too large, you should look for a way to subdivide it
(likely through a Sandwich stage with a shared Orchestrator and database) to decrease the
size and, correspondingly, complexity of its code and get multiple teams to work on the
resulting (sub)services. However, that makes sense only if the old service is not highly
cohesive – otherwise the resulting subsystem may be more complex than the original
service.
   Pros:
   ●​ You get an extra development team.
   ●​ The complexity of the code decreases (splitting an existing service) or does not
      increase (adding a new one).
   ●​ The new service is independently scalable.
   Cons:
   ●​ You add to the operations complexity by creating a new system component and
      several inter-component dependencies.
   ●​ There is a new point of failure, which means that bugs and outages become more
      likely.
   ●​ Performance (or at least the latency and cost efficiency) of the system will deteriorate
      because interservice communication is slow.
   ●​ You may have a hard time debugging use cases that involve both the old and new
      service.


   Merge services




    Patterns: Services, Monolith or Layers.
    Goal: accept the coupling of subdomains and improve performance.
    Prerequisite: the services use compatible technologies.
    If you see that several services communicate with each other almost as intensely as they
call their internal methods, then they probably belong together.
    If your use cases have too high a latency or you pay too much for CPU and traffic, the
issue may originate with the interservice communication, and merging the services should
help. No services, no headache.
    Alternatively, as the domain knowledge changes [DDD], you may have to merge much of
the code together only to subdivide it later along the updated subdomain boundaries. Which
means that you face lots of work for no reason.
    Pros:
    ●​ Improved performance.
    ●​ It becomes easy for parts of the merged code to access each other and share data.
    ●​ The new merged service or Monolith is easier to debug than the original Services.
    Cons:
    ●​ The development teams become even more interdependent.
    ●​ There is no good way to vary qualities by subdomain.
    ●​ You lose granular scalability by subdomain.
    ●​ The merged codebase may be too large for comfortable development.
    ●​ If anything fails, everything fails.
   Cluster services




    Patterns: Cell (Hexagonal Architecture, Services).
    Goal: reduce operational complexity, decouple subdomains, and improve performance.
    Prerequisite: there are distinct subdomains.
    When there are too many services, none sees the big picture: which components are
involved in a use case and why the system works the way it does. Moreover, managing tens
to hundreds of different services with their databases is hard and error-prone.
    Therefore, cluster the services which share a subdomain into a co-deployed cohesive
Cell.
    Pros:
    ●​ Managing ten Cells is much easier than managing a hundred services.
    ●​ More clear and independent subdomains as their interdependencies become explicit.
    ●​ Lower traffic because the closely communicating services are now co-located.
    ●​ Lower data storage requirements as the contents of the Cell may share a database.
    ●​ No boilerplate code for versioning or data views inside the Cell.
    Cons:
    ●​ The development teams that work on services that belong to a single Cell need to
       synchronize their actions.
    ●​ A Cell is usually scaled as a whole.
    Further steps:
    ●​ Complete the Cell encapsulation through the use of Adapters and Ambassador
       Plugins.
    ●​ Transform any strongly coupled Cells into Sandwiches.


   Evolutions of Services that add layers
   The most common modifications to a system of Services involve supplementary
system-wide layers which compensate for the inability of the services to share anything
among themselves:
   ●​ A Middleware knows of all the deployed service instances. It mediates
      communication between them and may manage their scaling and failure recovery.
   ●​ The Sidecars of a Service Mesh make a virtual layer of shared libraries for the
      Microservices it hosts.
   ●​ A Shared Database simplifies the initial phases of development and provides data
      consistency and interservice communication.
   ●​ Proxies stand between the system and its clients and take care of shared aspects
      that otherwise would need to be implemented by every service.
   ●​ An Orchestrator is the single place for the high-level logic of every use case.
   ●​ Transforming Services into a Sandwich greatly simplifies their integration.
   Add a Middleware




    Patterns: Middleware, Services.
    Goal: take care of scaling, recovery, and interservice communication without
programming it.
    Prerequisite: communication between the services is uniform.
    Distributed systems may fail in a zillion ways. You want to ruminate neither on that nor on
heisenbugs. And you probably want to have a framework for scaling the services and
restarting them after failure. Get a third-party Middleware! Let your programmers write the
business logic, not infrastructure.
    Pros:
    ●​ You don't invest your time in infrastructure.
    ●​ Scaling and error recovery are made easy.
    Cons:
    ●​ There may be a performance penalty which becomes worse for uncommon patterns
        of communication.
    ●​ The Middleware may become a single point of failure.
    Further steps:
    ●​ Use a Service Mesh for dynamic scaling and as a way to implement shared aspects.


   Use a Service Mesh




     Patterns: Service Mesh (Mesh, Middleware), Sidecar (Proxy), Services.
     Goal: support dynamic scaling and interservice communication out of the box; share
libraries among the services.
     Prerequisite: service instances are mostly stateless.
     The Microservices architecture boasts dynamic scaling under load thanks to its
Mesh-based Middleware. It also allows for the services to share libraries via their Sidecars –
additional containers co-located with each service instance – to avoid duplication of generic
code among the services.
   Pros:
   ●​ Dynamic scaling and error recovery.
   ●​ Available out of the box.
   ●​ Provides a way to implement shared aspects (cross-cutting concerns) once and use
      the resulting libraries in every service.
   Cons:
   ●​ Performance degrades because of the complex distributed infrastructure.
   ●​ You may suffer vendor lock-in.


   Use a Shared Repository




    Patterns: Shared Repository, Services.
    Goal: let the services share data, don’t invest in operating multiple databases.
    Prerequisite: the services use a uniform approach to persisting their data.
    You don’t really need every service to have a private database. A shared one is enough
in many cases.
    Pros:
    ●​ It is easy for the services to share and synchronize data.
    ●​ Lower operational complexity.
    ●​ No data duplication.
    Cons:
    ●​ All the services depend on the database schema which becomes hard to alter.
    ●​ The single database will limit performance of the system.
    ●​ It may also become a single point of failure.
    Further steps:
    ●​ Space-Based Architecture scales the data layer but it is a simple key-value store.
    ●​ Polyglot Persistence is about having multiple specialized data stores.
   Add a Proxy




   Patterns: Proxy, Services.
   Goal: use a standard infrastructure component on behalf of your entire system.
   Prerequisite: the system serves its clients in a uniform way.
   Putting a generic component between the system and its clients helps the programmers
concentrate on business logic rather than protocols, infrastructure, or even security.
   Pros:
   ●​ You get a choice of generic functionality without investing development time.
   ●​ It is an additional layer that isolates your system from both its clients and attackers.
   Cons:
   ●​ There is a latency penalty caused by the extra network hop.
   ●​ Each Proxy may be a single point of failure, or at least needs some admin oversight.
   Further steps:
   ●​ You can always add another kind of Proxy.
   ●​ If there are multiple clients that differ in their protocols, you can employ a stack of
      Proxies per client, resulting in Backends for Frontends.


   Use an Orchestrator




    Patterns: Orchestrator, Services.
    Goal: have the high-level logic of use cases distilled as intelligible code.
    Prerequisite: the use cases comprise sequences of high-level steps (which is very likely
to be true for a system of subdomain services).
    When a use case jumps over several services in a dance of choreography, there is no
easy way to understand it as there is no single place to see it in the code. It may be even
worse with Pipelined systems where the use cases are embodied in the structure of event
channels between the components.
    Extract the high-level business logic from the choreographed services or their
interconnections and put it into a dedicated component.
    Pros:
    ●​ You are not limited in the number and complexity of use cases anymore.
    ●​ The global use cases become much easier to debug.
    ●​ You have a new team dedicated to the interaction with customers, freeing the other
        teams to study their parts of the domain or work on code improvements.
    ●​ Many changes in the high-level logic can be implemented and deployed without
        touching the main services.
    ●​ The extra layer decouples the main services from the system’s clients and from each
        other.
    Cons:
    ●​ There is a performance penalty because the number of messages per use case
        doubles.
    ●​ The Orchestrator may become a single point of failure.
    ●​ Some flexibility is lost as the Orchestrator couples the services’ qualities.
    Further steps:
    ●​ If there are several clients that strongly vary in workflows, you can apply Backends
        for Frontends with an Orchestrator per client.
    ●​ If the Orchestrator grows too large, it can be divided into layers, services, or both; the
        latter option resulting in a Top-Down Hierarchy.
    ●​ The Orchestrator can be scaled and can have its own database.


   Make a Sandwich




     Patterns: Sandwich (Layers, Services, Shared Database (Shared Repository),
Orchestrator).
     Goal: simplify the integration of tightly coupled services.
     Prerequisite: the services use compatible technologies in their application and data
layers.
     Tightly coupled services waste a lot of programming effort and performance on
boilerplate communication and data transfer. At the same time, their domain logic remains
fairly independent, making full merge into a Monolith impractical.
     Try merging only the use cases and persistence while leaving the domain layer
subdivided.
     Pros:
     ●​ Use cases become much easier to debug.
     ●​ No boilerplate code for communication between the services.
     ●​ No data duplication or data transfer among the services.
     ●​ You have a new team dedicated to use cases and interaction with the customers.
   ●​ Many changes in use cases can be implemented and deployed without touching the
      domain logic.
   Cons:
   ●​ The services are coupled in their properties.
   ●​ There are now single points of failure that leave the system totally inoperational.
   ●​ The Shared Database limits the system’s performance.
   Further steps:
   ●​ Space-Based Architecture scales the data layer.


   Evolutions of a Pipeline
    Pipeline inherits its set of evolutions from Services. Components can be added, split in
two, merged or replaced. Many systems employ a Middleware (pub/sub or pipeline
framework), Shared Repository (which may be a database or file system), or Proxies.
    There are a couple of Pipeline-specific evolutions:
    ●​ The first service of the Pipeline can be promoted to Front Controller which tracks
       status updates for every request it handles.
    ●​ Adding an Orchestrator turns a Pipeline into Services. As the high-level business
       logic moves to the orchestration layer, the services don’t need to interact directly
       anymore, the interservice communication channels disappear, and the system turns
       into ordinary Orchestrated Services.


   Promote a service to Front Controller




    Patterns: Front Controller (Polyglot Persistence, Orchestrator), Pipeline (Services).
    Goal: allow for clients to query the state of their requests.
    Prerequisite: request processing steps are slow (may depend on human action).
    If the request processing steps require heavy calculations or manual action, then clients
may want to query the status of their requests, and analysts may want to see bottlenecks in
the Pipeline. Let the first service in the Pipeline track the state of all the running requests by
subscribing to status notifications from other services.
    Pros:
    ●​ The state of each running request is readily available.
    Cons:
    ●​ The first service in the pipeline becomes more complex and starts depending on
         every other service.
    Further steps:
    ●​ The Front Controller may be further promoted to Orchestrator if there is a need to
         support many complex scenarios.
   Add an Orchestrator




    Patterns: Orchestrator, Services.
    Goal: support many use cases.
    Prerequisite: performance degradation is acceptable.
    When a choreographed system is gradually extended with more and more use cases, it
is very likely to fall into integration hell where nobody understands how its components
interrelate. Extract the workflow logic into a dedicated service.
    Pros:
    ●​ New use cases are easy to add.
    ●​ Complex scenarios are supported.
    ●​ Error handling becomes trivial.
    ●​ The services don’t depend on each other.
    ●​ There is a single client-facing team, other teams are not under pressure from the
        business.
    ●​ It is easier to run actions in parallel.
    ●​ Global scenarios become debuggable.
    ●​ The services don’t need to be redeployed when the high-level logic changes.
    Cons:
    ●​ The number of messages in the system doubles, thus its performance may degrade.
    ●​ The Orchestrator may become a development and performance bottleneck, or a
        single point of failure.
    Further steps:
    ●​ If there are several clients that strongly vary in their workflows, you can apply
        Backends for Frontends with an Orchestrator per client.
    ●​ If the Orchestrator grows too large, it can be divided into layers, services, or both,
        with the latter option resulting in a Top-Down Hierarchy.
    ●​ The Orchestrator can be scaled and can have its own database.


   Evolutions of a Middleware
    A Middleware is unlikely to be removed (though it still may be replaced) once it is built
into a system. There are few evolutions as a Middleware is a third-party product and is
unlikely to be messed with:
    ●​ If the Middleware in use does not fit the preferred mode of communication between
        some of your services, there is an option to deploy a second specialized Middleware.
    ●​ If several existing systems need to be merged, that is accomplished by adding yet
        another layer of Middleware, resulting in a Bottom-Up Hierarchy (Bus of Buses).
   Add a secondary Middleware




    Patterns: Middleware.
    Goal: support specialized communication between scaled services.
    Prerequisite: the system relies on a Middleware for scaling.
    If the current Middleware is too generic for the system’s needs, you can add another one
for specialized communication. The new Middleware does not manage the instances of the
services.
    Pros:
    ●​ Supports specialized communication with no need to write code for tracking the
         instances of services.
    Cons:
    ●​ You still need to notify the new Middleware when an instance of a service is created
         or dies.
    ●​ There is an extra component to administer.


   Merge two systems by building a Bottom-Up Hierarchy




   Patterns: Bottom-up Hierarchy (Hierarchy, Middleware).
   Goal: integrate two systems without a heavy refactoring.
   Prerequisite: both systems use Middlewares.
   If we cannot change the way each subsystem’s services use its Middleware, we should
add a new Middleware to connect the existing Middlewares.
   Pros:
   ●​ No need to touch anything in the existing services.
   Cons:
   ●​ Performance suffers from the double conversion between protocols.
   ●​ There is a new component to fail (miserably).
   Evolutions of a Shared Repository
   Once a database appears, it is unlikely to go away. I see the following evolutions to
improve performance of the data layer:
   ●​ Shard the database.
   ●​ Use Space-Based Architecture for dynamic scalability.
   ●​ Divide the data into a private database per service.
   ●​ Deploy specialized databases (Polyglot Persistence).


   Shard the database




    Patterns: Sharding (Shards), Shared Repository, maybe Sharding Proxy.
    Goal: increase capacity and performance of the database.
    Prerequisite: the data is shardable (consists of independent records).
    If your database is overloaded and the data which it contains describes independent
entities (users, companies, or sales) you can deploy multiple instances of the database with
subsets of the data distributed among them. You will need to deploy a Sharding Proxy or the
services will have to find out which database shard to access by themselves, likely through
hashing the record’s primary key [DDIA] or with the help of an Ambassador. There is also a
good chance that several smaller tables will have to be replicated to all the shards or moved
to a dedicated Shared Database (resulting in Polyglot Persistence).
    Modern distributed databases support sharding out of the box, but an overgrown table
may still impact the performance of the database.
    Pros:
    ●​ Unlimited scalability.
    ●​ You don’t need to change your database vendor.
    ●​ Failure of a single database instance affects few users.
    Cons:
    ●​ You will need to manage many instances of the database.
    ●​ The application or a custom script may have to synchronize shared tables among the
        instances.
    ●​ There is no way to do joins or run aggregate functions (such as sum or count) over
        multiple shards – all that logic moves to the services that use the database.
    Further steps:
    ●​ Replicate each shard to improve fault tolerance and, possibly, read throughput.
    ●​ Polyglot Persistence or CQRS describe pre-calculating aggregates into another
        analytical database (Reporting Database).
    ●​ Space-Based Architecture may be cheaper as it scales dynamically. However, in its
        default and highly performant configuration it is prone to write collisions.
   Use Space-Based Architecture




    Patterns: Space-Based Architecture (Mesh, Shared Repository).
    Goal: dynamically scale throughput of the database.
    Prerequisite: data collisions are acceptable.
    Space-Based Architecture (SBA) duplicates the contents of a persistent database to a
distributed in-memory cache co-located with the services managed by the SBA’s
Middleware. That makes most data access operations very fast unless one needs to avoid
write collisions. The Mesh Middleware autoscales both the services and the associated data
cache under load, granting nearly perfect scalability. However, this architecture is costly
because of the amount of traffic and CPU time spent on replicating the data between the
Mesh nodes.
    Pros:
    ●​ Nearly unlimited dynamic scalability.
    ●​ Off-the-shelf solutions are available.
    ●​ Very high fault tolerance.
    Cons:
    ●​ Choose one: data collisions or mediocre performance.
    ●​ Low latency is guaranteed only when the entire dataset fits in the memory of a node.
    ●​ High operational cost because the nodes will send each other lots of data.
    ●​ No support for analytical queries.


   Move the data to private databases of services




    Patterns: Services, Layers.
    Goal: decouple the services, remove the performance bottleneck (Shared Database).
    Prerequisite: the domain data is weakly coupled.
    If the data clearly follows subdomains, it may be possible to subdivide it accordingly. The
services will become choreographed (or orchestrated if they have an integration layer)
instead of communicating through the shared data.
   Pros:
   ●​ The services become independent in their persistence and data processing
      technologies.
   ●​ Performance of the data layer, which tends to limit the scalability of the system, will
      likely improve thanks to the use of smaller specialized databases.
   Cons:
   ●​ The communication between the services and the synchronization of their data
      becomes a major issue.
   ●​ Joins of the data from different subdomains will not be available.
   ●​ Costs are likely to increase because of data transfer and duplication between the
      services.
   ●​ You will have to administrate multiple databases.
   Further steps:
   ●​ CQRS Views or a Query Service help a service access and join data that belongs to
      other services.


   Deploy specialized databases




   Patterns: Polyglot Persistence.
   Goal: improve performance and maybe fault tolerance of the data layer.
   Prerequisite: there are diverse data types or patterns of data access.
   It is very likely that you can either use specialized databases for various data types or
deploy read-only replicas of your data for queries.
   Pros:
   ●​ You can choose one of the many specialized databases available on the market.
   ●​ There is a good chance to significantly improve performance.
   ●​ Replication improves fault tolerance of your data layer.
   Cons:
   ●​ It may take effort to learn the new technologies and use them efficiently.
   ●​ Someone needs to see to the new database(s).
   ●​ You’ll likely need to work around replication lag [MP].


   Evolutions of a Proxy
    It usually makes little sense to get rid of a Proxy once it is integrated into the system. Its
only real drawback is a slight increase in latency for user requests which may be helped
through creation of bypass channels between the clients and a service which needs low
latency. The other drawback of the pattern, namely the Proxy’s being a single point of failure,
is countered by deploying multiple instances of the Proxy.
    As Proxies are usually third-party products, there is very little we can change about them:
    ●​ We can add another kind of a Proxy on top of the existing one.
   ●​ We can use a stack of Proxies per client, making Backends for Frontends.


   Add another Proxy




     Patterns: Proxy, Layers.
     Goal: avoid implementing generic functionality.
     Prerequisite: you don't have this kind of Proxy yet.
     A system is not limited to a single kind of Proxies. As a Proxy represents your system
without changing its function, Proxies are transparent, thus they are stackable.
     It often makes sense to colocate software Proxies or use a multifunctional Proxy to
reduce the number of network hops between the clients and the system. However, in a
highly loaded system Proxies may be resource-hungry, thus in some cases colocation
strikes back.
     Pros:
     ●​ You get another aspect of your system implemented for you.
     Cons:
     ●​ Latency degrades.
     ●​ More work for admins.
     ●​ Another point of possible failure.


   Deploy a Proxy per client type




    Patterns: Proxy, Backends for Frontends.
    Goal: let the aspects of communication vary among kinds of clients.
    Prerequisite: your system serves several kinds of clients.
    If you have internal and external clients, or admins and users, you may want to vary the
setup of Proxies for each kind of client, sometimes to the extent of physically separating
network communication paths, so that each kind of client is treated according to its
bandwidth, priority, and permissions.
   Pros:
   ●​ It is easy to set up various aspects of communication for a group of clients.
   Cons:
   ●​ More work for admins as the Proxies are duplicated.


   Evolutions of an Orchestrator
   Employing an Orchestrator has two pitfalls:
   ●​ The system becomes slower because too much communication is involved.
   ●​ A single Orchestrator may be found to be too large and rigid.

   There is one way to counter the first point and more ways to solve the second one:
   ●​ Subdivide the Orchestrator by the system’s subdomains, forming Layered Services
      and minimizing network communication.
   ●​ Subdivide the Orchestrator by the type of client, forming Backends for Frontends.
   ●​ Add another layer of orchestration.
   ●​ Build a Top-Down Hierarchy.


   Subdivide to form Layered Services




     Patterns: Orchestrated Three-Layered Services (Layered Services (Services, Layers)).
     Goal: simplify the Orchestrator, let the service teams own orchestration, decouple forces
for the services, and improve performance.
     Prerequisite: the high-level (orchestration) logic is weakly coupled between the
subdomains.
     If the orchestration logic mostly follows the subdomains, it may be possible to partition it
accordingly. Each service gets a part of the Orchestrator that mostly deals with its
subdomain but may call other services when needed. As a result, each service orchestrates
every other service. Still, a large part of orchestration becomes internal to each service,
meaning that fewer calls over the network are involved.
     Pros:
     ●​ You subdivide the large Orchestrator codebase.
     ●​ Performance is improved.
     ●​ The services become more independent in their quality attributes.
   Cons:
   ●​ You lose the client-facing orchestration team – now each service’s team will need to
      face its clients.
   ●​ Service teams become interdependent (while having equal rights), which may result
      in slow development and suboptimal decisions.
   ●​ There is no way to share code between different use cases or even take a look at all
      of the scenarios at once.
   Further steps:
   ●​ CQRS Views or a Query Service help a service access and join data that belongs to
      other services, further reducing the need for interservice communication.


   Subdivide to form Backends for Frontends




     Patterns: Backends for Frontends, Orchestrator.
     Goal: simplify the Orchestrator, employ a team per client type, and decouple the quality
attributes for clients.
     Prerequisite: clients vary in workflows and forces.
     When use cases for clients vary, it makes sense for each kind of client to have a
dedicated Orchestrator.
     Pros:
     ●​ The smaller Orchestrators are independent in qualities, technologies, and teams.
     ●​ The smaller Orchestrators are … well, smaller.
     Cons:
     ●​ There is no good way to share code between the Orchestrators.
     ●​ There are more system components.
     Further steps:
     ●​ You may want to add client-specific Proxies and, maybe, co-locate them with the
        Orchestrators to avoid the extra network hop.
     ●​ Adding another shared Orchestrator below the ones dedicated to clients creates a
        place for sharing functionality among the Orchestrators.
     ●​ If you are running Microservices over a Service Mesh, Sidecars may help to share
        generic code.
   Add a layer of orchestration




    Patterns: Orchestrator, Layers.
    Goal: implement simple use cases quickly, while still supporting complex ones.
    Prerequisite: use cases vary in their complexity.
    You may use two or three orchestration frameworks (engines) which differ in complexity.
A simple declarative tool may be enough for the majority of user requests, and falling back to
the custom-tailored code would be needed in rare complex cases.
    Pros:
    ●​ Simple scenarios are easy to write.
    ●​ You retain good flexibility with hand-written code when it is needed.
    Cons:
    ●​ Requires learning multiple technologies.
    ●​ More components mean more failures and more administration.
    ●​ Performance of complex requests may suffer from more indirection.
    Further steps:
    ●​ Subdivide one or more of the resulting orchestration layers to form Layered Services,
       Backends for Frontends, Hierarchy, or Cell-Based Architecture.


   Form a Hierarchy




    Patterns: Top-Down Hierarchy (Hierarchy).
    Goal: simplify the Orchestrator and, if possible, the services.
    Prerequisite: the domain is hierarchical.
    If an Orchestrator becomes too complex, some domains (e.g. IIoT or telecom) encourage
the use of a tree of Orchestrators. The most generic functionality is processed by its root and
each additional layer takes care of one aspect of the domain.
   Pros:
   ●​ Multiple specialized teams and technologies.
   ●​ Small codebase per team.
   ●​ Reasonable testability.
   ●​ Some decoupling of quality attributes.
   Cons:
   ●​ Hard to debug.
   ●​ Poor latency in global scenarios unless several layers of the hierarchy are colocated.


   Evolutions of a Sandwich
   Unique evolutions of a Sandwich involve the system’s domain logic or its topology:
   ●​ The domain-level services are independent enough to be easily added or removed.
   ●​ In most cases they share technologies, allowing for splitting or merging of the
      services.
   ●​ If the services are found to be strongly coupled, they can be merged into a monolithic
      layer, likely to be subdivided in a better way later on.
   ●​ Alternatively, the subdomains can be further decoupled.


   Add or remove a domain-level service




    Patterns: Sandwich.
    Goal: maintain effective development.
    Prerequisite: a new subdomain emerges or an old one becomes obsolete.
    Though the Sandwich architecture allows for subdomains to be pretty independent in
their logic, you should update your system’s high-level structure whenever there are drastic
changes in the domain knowledge or functional requirements. Creation or deletion of a
component often means forming or disbanding a team (see Inverse Conway Maneuver).
    Pros:
    ●​ The system’s architecture remains clear as it follows the domain knowledge.
    ●​ The development teams remain narrowly specialized, thus effective.
    ●​ Dead domain-level code is easily identified and removed.
    Cons:
    ●​ You may need to update your database schema.
    ●​ A newly established team takes time to learn its area of responsibility, while
        disbanding an old team disrupts almost everyone on the project.
    Split or merge domain-level services




    Patterns: Sandwich.
    Goal: maintain effective development.
    Prerequisite: the business requirements gradually diverge from your original vision.
    Ideally, each service should be kept cohesive, while the services should be decoupled
from each other. However, business likes to mess up your plans. If you ignore the results,
your teams will be slowed down by mutual dependencies or become overburdened by the
size of the components which they maintain. Therefore, restructure both the system and
teams once the divergence between the domain knowledge and system’s architecture starts
to negatively impact development.

If an architecture is misaligned with the domain which it models, some components implement functions which
don’t properly belong to them, while others need a lot of help from their neighbors. Many unnecessary
dependencies emerge between components and that both increases complexity (you cannot develop a component
without knowing other components) and slows down the system (calls between components tend to be
inefficient).

    Pros:
    ●​ The system’s architecture is realigned with the domain knowledge.
    ●​ The system components remain internally cohesive and decoupled from each other.
    ●​ The development teams stay narrowly specialized, thus effective.
    Cons:
    ●​ You will have to update the database schema and integration logic (use cases).
    ●​ Splitting or merging teams disrupts them.


    Merge all the domain-level services together




   Patterns: Layers.
   Goal: improve the system performance and, possibly, development efficiency.
   Prerequisite: the project is small but found to be strongly coupled.
   Often the project grows in an unexpected manner. If you see that the domain-level
services interact intensely, that likely means that you chose a wrong architecture. Revert to
Layers to remove the artificial interfaces. You may also consider merging the domain-level
teams if there are not too many people in them.
   Pros:
   ●​ Less indirection and boilerplate code.
   ●​ Improved performance which can be further optimized.
   Cons:
   ●​ Now all the teams face higher system complexity.
   ●​ The teams will share the codebase which means a high level of interdependency.


   Subdivide both shared layers




    Patterns: Three-Layered Services (Layered Services).
    Goal: fine-grained scalability, database performance optimization, and limited fault
tolerance.
    Prerequisite: the subdomains are loosely coupled in both use cases and data.
    It is natural to divide a Sandwich into Services, but only if your domain is not data-centric
(built around a Shared Repository) and your use cases are not too complex (requiring an
Orchestrator).
    Pros:
    ●​ Independent scaling and deployment of the services.
    ●​ Database technologies can be chosen on a per service basis.
    ●​ Simpler application and database components.
    ●​ Limited fault tolerance – if one of the services fails, others may still respond to clients.
    Cons:
    ●​ Complex use cases are hard to implement or debug.
    ●​ Poor latency for use cases that involve multiple subdomains.
    ●​ Any coupling in the data impairs performance and increases costs.
    ●​ Now you’ll have much more work for your DevOps.
   Appendix F. Format of a metapattern.
   The descriptions of most metapatterns follow the same format:


   Diagram
   The structural diagram (in abstractness-subdomain-sharding coordinates) of a typical
application of the metapattern. Please note that in practice the number and types of
components and their interactions may vary:
   ●​ Even though most diagrams show 3 layers or services, there are many 2-layered or
       4-layered systems, while the number of services may often be greater than 10.
   ●​ Extension metapatterns add a layer (or a layer of services) to an existing system,
       which is shown as Services, but may instead comprise Shards, Layers, or even a
       Monolith.
   ●​ Subtypes of Hierarchy or Mesh differ in their topologies. Only one is shown.
   ●​ Components of metapatterns may communicate in various ways that include
       in-process calls, RPC, asynchronous messaging, or streams. Only one of them is
       shown. Optional communication pathways may appear as dashed arrows.

    Most diagrams feature the following colors:
    ●​ Use cases (aka integration, orchestration, workflow or application logic) are shown in
        green. Those are high-level scenarios executed by user actions or signals from
        hardware which keep the system acting as a whole. Use cases are what your
        software does.
    ●​ Domain logic (business rules), shown in blue, is the set of algorithms that models the
        real-world system which your software describes. It is how your system solves its
        tasks.
    ●​ Generic code is white. It stands for tools and libraries unrelated to your business.
        Examples include communication protocols, data compression, and common maths.
    ●​ Data is gray. It includes business-critical in-memory state (e.g. user’s session) and
        persistent storage (in a database or files).
    Use cases and domain logic comprise business logic [PEAA] – the code that makes your
software different from whatever else is available on the market. It is this part of the system
which your customers pay for, and it usually is much larger than the other parts, which
makes business logic the primary focus of development.
    In choreographed systems use cases are defined by the web of communication channels
instead of the code inside the system’s components. That is represented by green arrows
and the overall lack of green areas on the diagrams of system components.


   Abstract
   Motto and the design goal.
   Known as: the list of aliases for the general metapattern.
   Structure: a short description of the structure of the metapattern.
   Type: system topology, extension component, or implementation.
   ●​ A system topology (Layers, Services and few others derived from them) makes the
       backbone of any system.
   ●​ An extension component is an addition to a system topology which modifies its
      properties.
   ●​ An implementation shows the internal structure of a component, usually hidden from
      its clients.
   A short table of benefits and drawbacks.
   References: select articles and books that describe the topic.

   After that, there follow two or three paragraphs of facts and ideas about the metapattern.


   Performance
    This section discusses the performance of the subject metapattern in scenarios of
various scope: simple requests or events that relate to a single subsystem are usually
processed much faster than those that touch multiple components.
    There are two kinds of performance: latency and throughput. Low latency is possible only
if few components are involved because inter-component communication, especially in
distributed systems, increases latency. Contrariwise, throughput depends on the number of
components that work in parallel, thus it scales together with the system.
    This section may also discuss optimization techniques that apply to the metapattern.


   Dependencies
    Some components of the metapattern depend on other components. If a component
changes, everything that depends on it may need to be re-tested with the updated version. If
a component’s interface changes, all the components that depend on it must be updated.
Therefore, components that evolve quickly should depend on others, not the other way
around.
    Some patterns, such as Hexagonal Architecture, use Adapters to break dependencies.
An Adapter depends on components on both sides of itself, making those components
independent of each other. The Adapters are small enough to update quickly, and may easily
be replaced with stubs for testing or running a component in isolation.


   Applicability
   Here follows a list of types of projects which may benefit from applying the architecture
under review, and another list of those which it is more likely to hurt.


   Relations
    These are illustrated through an optional sequence of diagrams, showing the (extension
or implementation) metapattern applied to various kinds of architectures, followed by a list of
relations between the current and other metapatterns.


   Variants and examples
   A metapattern usually unites many variations of several patterns. Here we may have a
section per dimension of variability, and often another section with well-known patterns and
architectures that match the metapattern.
    When a pattern is listed under several metapatterns (as often seen with extension
components), the headers of the multiple pattern descriptions cross-link to each other.
    In other cases I had to include several variants that do not properly belong to the
metapattern under review, just to avoid confusion with terminology and point the reader to
the right chapter. For example, Modular Monolith has a module per subdomain, thus it
belongs to Services rather than Monolith. Still, when the chapter on Monolith was not
mentioning it, I was blamed for misunderstanding the Monolithic Architecture. Such patterns
are marked as (misapplied) or (inexact).
    I tried to show the difference between synonymous names for every variant or example
whenever I could identify one.


   Evolutions
    This section covers a brief summary of possible changes to the architecture under
review. Each change leads to a new architecture which usually belongs to another
metapattern.

   Appendix E discusses many evolutions in greater detail:
   ●​ A diagram that shows the original and resulting structures.
   ●​ The list of patterns, present in the resulting architecture. More general forms of each
      pattern are given in parentheses, i.e. Pattern (Metapattern (Parent Metapattern)).
   ●​ The goal(s) of the transition.
   ●​ The prerequisites that enable the change.
   ●​ A short description of the change and the resulting system.
   ●​ Lists of pros and cons of the evolution.
   ●​ An optional list of metapatterns that the resulting system may evolve into and their
      benefits in the context of the current evolution.
   Appendix G. Glossary.
     Abstractness – the scope of information that a concept operates. Highly abstract
concepts describe the system’s behavior in less words.
     Action – an act of a system that changes its environment.
     API (application programming interface) – a set of methods or messages that a
component exposes to its clients.
     Application – the most abstract layer that usually integrates components of a less
abstract layer.
     Architectural pattern – a way to structure a system or a part of a system to achieve
desirable properties (address a set of forces).
     Architectural style – see architecture.
     Architecture – the structure (components and their interactions) of a system which
follows a certain framework or guidelines.
     ASS diagram – a structural diagram with abstraction, subdomain and sharding for
coordinates.
     Asynchronous communication – the mode of communication when the sender of the
request message does not stop the execution of its scenario to wait for the confirmation
message.
     Attack surface – the amount of components and functionality that faces an external
network (potentially exposed to hackers).
     Availability – the percentage of time that the system is operational (satisfies its users).
     Bounded context – a subset of requirements and code that shares a set of concepts.
Usually consists of internals of a component and APIs of all the components it uses.
     Business logic – the thing that users pay for. It is the heart of the business and is usually
the largest part of the project. You cannot buy business logic, only implement it. Business
logic comprises use cases and business rules.
     Business rules – domain concepts and their relations. They make the low-level half of
business logic.
     Choreography – a kind of workflow in which components that belong to the same level of
abstractness cooperate to implement a use case.
     Client – an external component or system that makes use of a component or system in
question.
     Cohesion – the density of logical connections between entities inside a component.
     Colocated – running in the same address space (process) on the same hardware.
     Communication – transfer of data or signals in a system.
     Complexity – the cognitive load caused by the quantity of entities (concepts or modules)
and their relations that a programmer needs to operate.
     Component – an encapsulated part of a system. It exposes an API to the system's
clients and/or other components of the system.
     Concept – a notion of an element of a system's behavior, usually present in
requirements.
     Contract – the informal rules for the behavior of a component expected by its clients.
     Control – a kind of system that supervises physical entities or external programs.
     Coupling – the density of logical connections between components.
     Cross-cutting concern – a functionality that should be present in multiple components.
     Data store – anything where data can be placed or retrieved. Includes databases, file
systems, and cloud storage.
     Database – a service for storing, retrieving, and analyzing data.
     Debugging – trying to force the system to behave correctly from the user’s point of view.
     Deployment – uploading a component to the hardware that will execute it.
     Design – planning for the best way to write code.
     Design – see architecture.
     Design space – the multitude of possible ways to design a given project.
     Development – building a project for its users. Usually involves intermixed design,
implementation, debugging and testing phases.
     Distributed – spread over multiple computers that communicate via a network.
     Domain – the whole of knowledge (including requirements) that is needed to build a
system.
     Domain – the middle layer of a system that contains its business rules.
     Event – a signal that carries some meaning for a system or component. Events may
carry data.
     Fault tolerance – the ability of a system to remain (at least partially) operational if one or
more of its components fail (become inaccessible due to a hang, crash or a hardware
failure).
     Forces – restrictions on the design and development of a system based on the qualities it
should meet (see non-functional requirements) and organizational limitations (such as time,
budget and skills).
     Functional requirements – the requirements that describe inputs and outputs of a
system, but not its performance or stability.
     Global use case – a use case that involves most of the components of a system. Such
scenarios are strongly affected by the system’s structure.
     Implementation – the process of writing code.
     Implementation – internals of a component.
     Infrastructure – the lowest layer of a system that provides general-purpose functionality
(tools) to its upper layers.
     Input – events or data that a system reacts to.
     Integration – see orchestration.
     Integration complexity – the complexity of understanding how individual components
interact to make a system.
     Interactions – the kinds and routes of communication between components of a system.
     Interface – see API.
     Latency – the delay between a system’s receiving input and producing a corresponding
output.
     Layers – components of a system partitioned by the level of abstraction.
     Messaging – communication by sending short pieces of data.
     Method call – invocation of an interface method (or procedure) of a component by
another component.
     Metapattern – a cluster of patterns that have similar topologies and address related
issues.
     Module – a colocated (in-process) component.
     Non-functional requirements (NFRs) – expected properties of a system (such as its
stability or response time) which are crucial for the system to be built, deployed, and used
successfully. Closely related to qualities and forces.
    Notification – an event that one component sends to another component(s) to inform
them of some change.
    Operational complexity – see integration complexity.
    Orchestration – a kind of workflow where a single dedicated component (Orchestrator)
makes use of (usually multiple) less abstract components. Facade [GoF] is a good example.
    Output – actions or data that a system produces.
    Pattern – a documented approach (blueprint) for solving a recurrent programming issue.
    Pattern Language – a set of interrelated patterns intended to cover most aspects of
designing systems in a target domain.
    Performance – a measure of a system’s throughput, latency and resource consumption.
    Persistent data – data which survives rebooting the software.
    Pipeline – a set of components for stepwise processing of data.
    Processing – transformation of input data into output data.
    Project – the process of making a system.
    Pub/sub (publish/subscribe) – a mode of communication when one component
(subscriber) receives a subset of notifications from another component (publisher). It is the
subscriber that chooses which notifications it is interested in.
    Qualities – the properties which a component or (sub)system manifests to satisfy forces.
    Real-time – a force that requires the system to respond to incoming events immediately.
    Request/confirmation – a pair of messages between two components (Requestor and
Executor). The request describes an action that the requestor wants the executor to run (R
=> E). The confirmation describes the results of the execution (R <= E).
    Requirements – a set of rules that describe the correct (expected) behavior of the
system.
    Resources – CPU, memory, network bandwidth and other stuff that costs money.
    Scaling – ability to increase throughput of a system by providing it with more resources.
    Scenario – see use case.
    Service – a distributed component.
    Services – components of a system partitioned by subdomain.
    Sharding – deploying multiple instances of a component.
    Single point of failure – a software or hardware component which if fails makes the entire
system non-operational. High-availability systems should avoid single points of failure.
    SPI (service provider interface) – a set of methods or messages that a component
expects to be supported by the components it uses.
    State – data that a component keeps between processing its inputs.
    Structural diagram – a graphical representation of the structure of a (sub-)system that
shows components and their interactions.
    Stub – a very simple implementation of a module that allows other components that use
it to run without starting the original module. Stubs are used to implement modules
concurrently or test them in isolation.
    Subdomain – a distinct cohesive part of domain knowledge.
    Synchronous communication – the mode of communication when the requesting
component waits for results of its request to another component before continuing to run its
task.
    System – a self-sufficient set of communicating components that were brought together
or implemented to satisfy its users (by running use cases).
    Task – a high-level sequence of execution steps. Similar to use case or scenario.
    Team – a few programmers and testers that work on a component. Teams of more than
5 members lose productivity to communication overhead.
    Testing – checking how satisfactorily the system behaves.
    Throughput – the amount of data a system can process per unit of time.
    Topology – A map of system components and their relations, similar to a structural
diagram.
    Use case – a behavior expected by system’s users. A system is implemented to run use
cases. Use cases are the high-level half of business logic.
    User – a human that uses a system and usually pays well if satisfied with its behavior.
    Vendor lock-in – a pitfall when a system relies on an external provider so much that it is
impossible to change the provider. It is similar to falling prey to a monopoly.
    Workflow – a sequence of actions (messages or method calls) required to implement a
use case.
   Appendix H. History of changes.
0.1 (2020) – Description of my semisynchronous Proactor architecture for a VoIP gateway,
published by dou.ua. It received very positive feedback and lots of comments from the
community.
0.2 (2020) – The same in a more official style for the (Corona-)PLoP’20 conference.
0.3 (2021) – Comparison of choreography and orchestration for dou.ua. No impact.
0.4 (2022) – A series of 5 articles that looked into local and distributed architectures by
applying the actor model. Positive feedback from dou.ua, but the series was interrupted by
the war.
0.5 (2023) – The same series in English, published by ITNEXT and upvoted by
r/softwarearchitecture.
0.6 (2023) – I attempted to rebuild the series for InfoQ but the first article was rejected as
impractical (technology-agnostic).
0.7 (09-2024) – Chapters from this book, published by ITNEXT. Some of them were boosted
by Medium.
0.8 (11-2024) – The complete book as a pdf. Clients were changed to mid-brown. Detailed
evolutions were moved to the appendix. Rejected by Manning (the free license and color
diagrams make the book unprofitable) and O’Reilly (it would get in the way of their
bestsellers). Ignored by Addisson-Wesley.
0.9 (12-2024) – Integrated patterns from [DDS, LDDD, SAHP] and Internet sources, mostly
affecting Shards, Pipeline, Proxy, Orchestrator and Hexagonal Architecture. Added diagrams
for Polyglot Persistence with derived storage and detailed evolutions for Pipeline.
Downgraded analytical chapters to sections and added a couple of new ones. Extended the
ambiguous patterns chapter. Improved the structure of the variants sections of metapatterns:
now each synonym has a short description. Fixed alignment of text and figures. Liked by
r/softwarearchitecture. Rejected by The Pragmatic Programmer (they want “hands-on,
actionable content”). Ignored by No Starch Press and Packt.
1.0 (04-2025) – Integrated [DEDS]. Integration logic (use cases) is now in green. Added
MVC- and MVP-related patterns and a section on Programming and architectural paradigms.
Replaced the chapter on control and processing with a new one about Four kinds of
software and added another one called The heart of software architecture. Made minor
changes all over the book. Now I know how to generate a table of contents for both EPUB
and PDF versions. Ignored by Wikibooks.
1.1 (07-2025) – Lars Noodén edited the book, fixing my poor English. Patterns are now in
Title Case Italics. Domain-Oriented Microservice Architecture was added. There are now
short explanation sections (in gray) throughout the book. Rejected by EuroPLoP and
AsianPLoP because I was unable to attend the conferences in person. Ignored by the main
PLoP.
1.2 (05-2026) – New chapters: System topologies and Sandwich (replaced the boring
Combined Component). Added Cell, ECB, User Interface, Pedestals, examples of Plugins,
and descriptions of layer roles. Changed the diagram for Hexagonal Architecture. Made
many minor alterations. The book passed another cycle of editing.
Appendix I. Index of patterns.
Abstraction Layer (as a Proxy)
Abstraction Layer (as a part of Hexagonal Architecture)
Action-Domain-Responder (ADR)
Actors (architecture)
Actors (as Mesh)
Actors (backend)
Actors (create on demand)
Actors (embedded systems)
Actors (scope)
Adapter
Add-in (component)
Addon (component)
Aggregate Data Product Quantum (Data Mesh)
Ambassador
Ambassador Plugin
Anticorruption Layer (as a Proxy)
Anticorruption Layer (as a part of Hexagonal Architecture)
API Composer
API Gateway (as an Orchestrator)
API Gateway (as a Proxy)
API Rate Limiter
API Service (adapter)
API Throttling
Application Layer (Orchestrator)
Application Service
Aspects (Plugins)
Atomically Consistent Saga
Automotive SOA (as Service-Oriented Architecture)
AUTOSAR Classic Platform (as Microkernel)
Backend for Frontend (adapter)
Backends for Frontends (BFF)
Batch Processing
Big Ball of Mud
Blackboard
Blackboard System
Bottom-Up Hierarchy
Boundary-Control-Entity (BCE)
Broker (Middleware)
Broker Topology Event-Driven Architecture
Bus of Buses
Cache (read-through)
Cache-Aside
Caching Layer
Cell (WSO2 definition)
Cell Gateway (WSO2 Cell-Based Architecture)
Cell Router (Amazon Cell-Based Architecture)
Cell-Based Architecture (WSO2 version)
Cell-Based Microservice Architecture (WSO2 version)
Cells (Amazon definition)
Choreographed Event-Driven Architecture
Choreographed Two-Layered Services
Clean Architecture
Cluster (group of services)
Command Line Interface (CLI)
Command Query Responsibility Segregation (CQRS)
Composed Message Processor
Configuration File
Configurator
Container Orchestrator
Content Delivery Network (CDN)
Control (Orchestrator)
Coordinator (Saga)
CQRS View Database
Create on Demand (temporary instances)
Data Archiving
Data Domain
Data File
Data Grid (Space-Based Architecture)
Data Lake
Data Mesh
Data Product Quantum (DPQ)
Data Warehouse
Database Cache
Database Abstraction Layer (DBAL or DAL)
Dependency Inversion
Deployment Manager
Device Drivers
Direct Server Return
Dispatcher (Proxy)
Distributed Cache
Distributed Middleware
Distributed Monolith
Distributed Runtime (client point of view)
Distributed Runtime (internals)
Document-View
Domain (Uber definition for WSO2-style Cell)
Domain-Driven Design (layers)
Domain-Oriented Microservice Architecture (DOMA)
Domain Services (scope)
Domain-Specific Language (DSL)
Driver
Edge Service
Embedded systems (layers)
Enterprise Service Bus (as Middleware)
Enterprise Service Bus (as Orchestrator)
Enterprise Service-Oriented Architecture
Entity-Boundary-Control (EBC)
Entity-Control-Boundary (ECB)
Event Collaboration
Event-Driven Architecture (EDA)
Event Mediator (as Middleware)
Event Mediator (as Orchestrator)
Event-Sourced View
Eventually Consistent Saga
Extension (component)
Extension Architecture
External Search Index
FaaS (nanoservices)
FaaS (pipelined)
Facade
Firewall
Flavors (Plugins)
Front Controller (query service of a pipeline)
Frontend
Full Proxy
Game Development Engine
Gateway (adapter)
Gateway Aggregation
Graphical User Interface (GUI)
Grid
Half-Proxy
Half-Sync/Half-Async
Hardware Abstraction Layer (HAL)
Hexagonal Architecture
Hexagonal Service
Hierarchical Model-View-Controller (HMVC)
Hierarchy
Historical Data
Hooks (Plugins)
Human-Machine Interface (HMI)
Hypervisor
In-Depth Hierarchy
Ingress Controller
Instances
Integration Database
Integration Service
Integration Microservice
Interpreter
Lambda Monolith
Lambdalith
Lambdas
Layered Architecture
Layered Microservice Architecture (Backends for Frontends)
Layered Monolith
Layered Service
Layered Services (architecture)
Layers
Leaf-Spine Architecture
Load Balancer
Logic Extension
Macroservices
Man-Machine Interface (MMI)
MapReduce
Materialized View
Mediator
Memory Image
Mesh
Message Broker
Message Bus
Message Translator (adapter)
Messaging Grid (Space-Based Architecture)
Microgateway
Microkernel
Microkernel (Plugins)
Microkernel Architecture (Plugins)
Microservices (architecture)
Microservices (scope)
Middleware
Model 1 (MVC1)
Model 2 (MVC2)
Model-View-Adapter (MVA)
Model-View-Controller (MVC)
Model-View-Presenter (MVP)
Model-View-ViewModel (MVVM)
Modular Monolith
Modules
Modulith
Monolambda (lambda Monolith)
Monolith
Monolithic Architecture
Monolithic Service
Multitenancy
Multitier Architecture
Multi-Worker
Nanoservices (API layer)
Nanoservices (as runtime)
Nanoservices (as a Sandwich)
Nanoservices (pipelined)
Nanoservices (scope)
Nanoservices (SOA)
Native Data Product Quantum (sDPQ)
Nearline System
Network of Networks
N-Tier Architecture
Offline System
Onion Architecture
Open Host Service (as a Proxy)
Open Host Service (as a part of Hexagonal Architecture)
Operating System
Operating System Abstraction Layer (OSAL or OAL)
Operator Interface
Orchestrated Saga
Orchestrated Services
Orchestrated Three-Layered Services
Orchestrator
Orchestrator of Orchestrators
Partition
Pedestal
Peer-to-Peer Networks
Persistent Event Log (as Middleware)
Persistent Event Log (as Shared Repository)
Pipeline
Pipes and Filters
Platform Abstraction Layer (PAL)
Pluggable Component Framework
Plug-In Architecture
Plugin (component)
Plugins
Polyglot Persistence
Ports and Adapters
Pool (stateless instances)
Presentation-Abstraction-Control (PAC)
Presentation Layer
Proactor
Process Manager
Processing Grid (Space-Based Architecture)
Proxy
Published Language
Query Service
Rate Limiter
Reactor (multi-threaded)
Reactor (single-threaded)
(Re)Actor-with-Extractors
Read-Only Replicas
Read-Through Cache
Reflection (Plugins)
Remote Facade
Replica
Replicated Cache
Replicated Load-Balanced Services (instances)
Reporting Database
Repository
Request Hedging
Response Cache
Resource-Method-Representation (RMR)
Reverse Proxy
Saga Engine (Microkernel)
Saga Execution Component
Saga Orchestrator
Sandwich
Scaled Service
Scatter-Gather
Scheduler
Script
Segmented Microservice Architecture
Separated Presentation
Service-Based Architecture (architecture)
Service-Based Architecture (shared database)
Service Layer (Orchestrator)
Service Mesh (as Mesh)
Service Mesh (as Middleware)
Service of Services
Service-Oriented Architecture (SOA)
Services
Services of Services
Sharding (persistent slices of data)
Sharding Proxy
Shards
Shared Database
Shared Databases (Polyglot Persistence)
Shared Event Store (as Middleware)
Shared Event Store (as Shared Repository)
Shared File System
Shared Memory
Shared Repository
Sidecar
Software Framework (Microkernel)
Source-Aligned Data Product Quantum (Data Mesh)
Space-Based Architecture (as Mesh)
Space-Based Architecture (as Sandwich)
Specialized Databases
Spine-Leaf Architecture
Stamp Coupling
Strategy (Plugins)
Stream Processing
Three-Tier Architecture
Tiers
Top-Down Hierarchy
Transaction Script
User Interface
Virtualizer
Work Queue
Workflow System
Workflow Owner (Orchestrator)
Wrapper Facade (Orchestrator)
Write-Behind Cache
Write-Through Cache
