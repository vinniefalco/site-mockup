window.WG21_EDITORIALS = [
  {
    "paperId": "P2688R7",
    "mailing": "2026-12",
    "paperTitle": "Pattern Matching with `match` and `case`",
    "authors": [
      "Michael Park"
    ],
    "authorSlugs": [
      "michael-park"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P2688R7/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p2688r7.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Pattern Matching Finally Looks Like C++ - Now Comes the Systems Work",
    "wireHeadline": "P2688R7 Pattern Matching Reset Wins EWG Consensus but Faces Library and Wording Hurdles",
    "summary": "Michael Park's P2688R7 tightens the prefix `match` redesign that won 33-11-2-0-0 EWG consensus in Búzios and begins C++29 core wording around ordinary C++ declarations. Shipping the feature now depends on keeping `<meta>` out of `<type_traits>`, aligning customization traits with library companion P4688R0, and finishing module serialization and normative wording.",
    "takeaways": [
      "**Prefix Syntax Payoff:** Placing contextual `match` up front and reusing ordinary C++ declarations with restricted initialization rules prevents silent `std::variant` conversion hijacking while passing Chromium and LLVM collision audits.",
      "**Header and Protocol Drift:** Housing reflection-backed customization traits inside `<type_traits>` risks pulling `<meta>` into freestanding builds, while P2688R7 and library companion P4688R0 already specify incompatible trait hooks and `std::variant` projections.",
      "**Runtime and Toolchain Hurdles:** Template-dependent `dynamic_cast` dispatch, residual states that fall through in void matches yet terminate in expressions, in-memory Clang tables that block C++20 module serialization, and unfinished core wording all require resolution before C++29."
    ],
    "artworkCaption": "Replacing postfix syntax with prefix `match` and ordinary declarations turned Hagenberg's C++26 stall into a 33-11-2-0-0 Búzios consensus, shifting P2688R7's C++29 test to headers, modules, and core wording.",
    "artwork": "assets/artwork/p2688r7-artwork.jpg",
    "artworkAlt": "Graphite illustration of required and fallback pattern-matching valves in a greenhouse"
  },
  {
    "paperId": "P3097R4",
    "mailing": "2026-12",
    "paperTitle": "Contracts for C++: Virtual functions",
    "authors": [
      "Timur Doumler",
      "Joshua Berne",
      "Gašper Ažman"
    ],
    "authorSlugs": [
      "timur-doumler",
      "joshua-berne",
      "gasper-azman"
    ],
    "groups": [
      "CWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3097R4/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3097r4.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Zero Strongly For on Virtual Function Contracts",
    "wireHeadline": "P3097R4 Leaves Virtual Function Contracts in C++29 After Lopsided Búzios EWG Vote",
    "summary": "P3097R4 records EWG's 0-7-14-28-17 Búzios vote against splicing virtual-function contracts into the second C++26 Draft International Standard, fixing a mistaken polymorphic example from P3097R3 while leaving the split caller-facing and callee-facing model in C++29. Companion `noexcept` wording repairs in P4493R0 and a configurable GCC alternative in P4427R1 show why the feature needs C++29's two-year runway.",
    "takeaways": [
      "**Split Virtual Dispatch:** Virtual calls run caller-facing `pre` and `post` assertions from the static base declaration and callee-facing assertions from the dynamic final overrider, protecting separately compiled shared libraries while still failing base preconditions on widened overrides and dropping caller checks on pointer-to-member calls.",
      "**Rhetoric Versus Prototypes:** P3097R4 declares its design the only viable C++ solution by citing P3600R0 five times while rolling that paper's date to January 2027, in the same mailing where Ville Voutilainen's P4427R1 ships a live GCC branch with configurable contract inheritance.",
      "**Wording and ABI Seams:** Same-mailing fix P4493R0 binds throwing violation handlers on `noexcept` overrides to each attached declaration rather than triggering `std::terminate` or dynamic ABI queries, while C++26's P4451R2 forced the Project Editor in N5071 to bump C++29's `__cpp_contracts` value to December 2026."
    ],
    "artworkCaption": "In Búzios, EWG voted 0-7-14-28-17 against splicing P3097's split `pre` and `post` virtual dispatch checks into the second C++26 ballot, leaving the contested machinery on C++29's two-year track.",
    "artwork": "assets/artwork/p3097r4-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway switchman locking a mainline turnout while an unfinished iron carriage sits chocked on a siding beneath twin semaphore gantries."
  },
  {
    "paperId": "P1000R9",
    "mailing": "2026-12",
    "paperTitle": "Proposed C++ IS schedule",
    "authors": [
      "Guy Davidson"
    ],
    "authorSlugs": [
      "guy-davidson"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P1000R9/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p1000r9.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "The C++ Train Schedule That Forgot October Happened",
    "wireHeadline": "WG21 Schedule P1000R9 Splices In C++26 Rescue Vote While Squeezing C++29 Design Window",
    "summary": "Convenor Guy Davidson updates WG21's master schedule in P1000R9 after C++26 failed its October 2026 enquiry ballot, adding a December 18 virtual plenary while retaining pre-2023 train-model prose days after Búzios twice voted against pulling Contracts. Sliding C++29 front-loading to Istanbul while holding every later cutoff firm squeezes C++29's design window as C++26 races ISO's 36-month cancellation clock.",
    "takeaways": [
      "**Train Bargain Broken:** P1000R9 still states that unready features get yanked so the standard ships on time, even though WG21 in Búzios twice voted down removing Contracts (56 to 92 and 41 to 90 in N5069) after ten National Bodies asked to pull it in the failed October 2026 enquiry ballot.",
      "**Compressed C++29 Runway:** Shifting C++29 front-loading to Istanbul while keeping the Budapest cutoff, Kona feature freeze, and Madrid Committee Draft fixed cuts a third of early design time, and any spring rework on C++26 against ISO's 36-month cancellation limit threatens to push C++29 into 2030.",
      "**Outdated Process Rules:** Exception and FAQ text retained verbatim from P1000R7 and P1000R8 still cites plenary national positions abolished at Varna in 2023 (N4957) and claims major features incubate in Technical Specifications despite Contracts, reflection, and `std::execution` landing directly on the working draft."
    ],
    "artworkCaption": "P1000R9 splices an emergency December stop into the stalled C++26 schedule while holding C++29's downstream freeze dates fixed after Búzios twice voted to keep Contracts aboard.",
    "artwork": "assets/artwork/p1000r9-artwork.jpg",
    "artworkAlt": "Graphite illustration of a stationmaster splicing a blank slat into a railway timetable above a chained freight locomotive, a cramped successor train, and a recessed clockwork dial."
  },
  {
    "paperId": "P2716R0",
    "mailing": "2026-12",
    "paperTitle": "C++ White Paper Train",
    "authors": [
      "René Ferdinand Rivera Morell"
    ],
    "authorSlugs": [
      "rene-ferdinand-rivera-morell"
    ],
    "groups": [
      "EWG",
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P2716R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p2716r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "The White Paper Train Runs Out of Track at ISO",
    "wireHeadline": "P2716R0 Plan for Annual SC 22 C++ White Papers Collides With ISO Rules and ABI Limits",
    "summary": "In the December 2026 post-Búzios mailing after the C++26 Enquiry ballot failed, René Ferdinand Rivera Morell's P2716R0 proposes replacing three-year ISO/IEC 14882 releases with annual SC 22 White Papers and six-year standards. Yet SC 22 White Papers remain non-normative documents under ISO copyright, while annual ballots triple volunteer workload and rolling past National Body objections compounds Enquiry ballot risk.",
    "takeaways": [
      "**White Paper legal limits:** SC 22 White Papers like N5036 are experimental, non-normative committee documents bound by ISO's all-rights-reserved copyright, blocking P2716R0's plan to publish the 2,000-page C++ specification outside ISO's paywall.",
      "**Compounded Enquiry ballot risk:** Tripling formal SC 22 votes taxes volunteer national mirror committees while letting unresolved technical objections and formatting debt accumulate for five years ahead of a mandatory 12-week Enquiry ballot.",
      "**Vendor ABI realities:** GCC, Clang, and MSVC already ship draft features behind preview flags within months of plenary polls, yet permanent ABI lock-in across Itanium and MSVC symbol mangling and object layouts governs production stability while six-year standards delay regulated users."
    ],
    "artworkCaption": "P2716R0's annual White Paper train rolls past National Body disapprovals for five years, piling unresolved design defects, ABI disputes, and ISO formatting debt onto a single Year 6 Enquiry ballot.",
    "artwork": "assets/artwork/p2716r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a small White Paper rail sidecar pulling overloaded cars of folios and gears past five halt signals into a Year 6 Enquiry wall."
  },
  {
    "paperId": "P2806R6",
    "mailing": "2026-12",
    "paperTitle": "do expressions",
    "authors": [
      "Barry Revzin",
      "Bruno Cardoso Lopes",
      "Zach Laine",
      "Michael Park"
    ],
    "authorSlugs": [
      "barry-revzin",
      "bruno-cardoso-lopes",
      "zach-laine",
      "michael-park"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P2806R6/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p2806r6.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Do Expressions Come Back from Búzios Leaner but Still Unfinished",
    "wireHeadline": "P2806R6 Narrows Do Expressions to Block Scope While Reachability Gaps Remain",
    "summary": "After EWG held P2806R5 back at Búzios, P2806R6 by Barry Revzin, Bruno Cardoso Lopes, Zach Laine, and Michael Park limits `do` expressions to block scope and restores `do return` so multi-statement subexpressions yield values while preserving outer control flow. Reaching CWG still requires portable reachability rules, separating the bracketed lifetime hoist, and fixing four wording gaps.",
    "takeaways": [
      "**Unportable Reachability Rule:** Rejecting non-void `do` expressions that can fall off the end threatens build portability between GCC and Clang until ISO/IEC 14882 defines syntactic reachability and moves noreturn attribute handling from a non-normative note into normative rules reconciled with P2552R2.",
      "**Speculative Lifetime Hoist:** The optional square-bracket initializer list looks like a C++14 lambda init-capture while deducing forwarding references, revives a direction Tokyo EWG declined on P2806R2 (2-4-3-9-3), and risks freezing syntax into C++29 that pattern matching in P2688R6 already obsoletes.",
      "**Four CWG Wording Gaps:** Advancing past EWG requires closing concrete wording omissions covering `goto` jumps from variable initializers into scope, postfix disambiguation on `do` expressions, C++26 expansion statements and explicit return types, and immediate-context template substitution."
    ],
    "artworkCaption": "P2806R6 restores `do return` and block scope so outer control flow passes straight through `do` expressions, leaving portable reachability, lifetime hoists, and core wording as the final hurdles before CWG.",
    "artwork": "assets/artwork/p2806r6-artwork.jpg",
    "artworkAlt": "Graphite illustration of a vaulted waterworks with water flowing through a narrowed SCOPE sluice beside an iron hoist, conflicting gauges, an EXIT spillway, and masonry seams."
  },
  {
    "paperId": "P0260R23",
    "mailing": "2026-12",
    "paperTitle": "C++ Concurrent Queues",
    "authors": [
      "Detlef Vollmann",
      "Lawrence Crowl",
      "Chris Mysen",
      "Gor Nishanov"
    ],
    "authorSlugs": [
      "detlef-vollmann",
      "lawrence-crowl",
      "chris-mysen",
      "gor-nishanov"
    ],
    "groups": [
      "LEWG",
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P0260R23/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p0260r23.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Twenty-Four Revisions Later, Concurrent Queues Still Fail Their Own Concepts",
    "wireHeadline": "P0260R23 Concurrent Queues Head Back to LEWG With Concept Bugs and Async Design Debt",
    "summary": "P0260R23 returns to LEWG and LWG targeting C++29 with restored public concurrent queue concepts and a fixed-size bounded queue after years of subgroup churn. Uncompiled wording currently leaves the concrete class failing its own concepts, while combining blocking, non-blocking, and `std::execution` operations forces a premature busy-async workaround into the interface.",
    "takeaways": [
      "**Unverified Normative Wording:** Zero-argument emplace requirements reject non-default-constructible elements, missing opt-in tags and `noexcept` qualifiers break concept satisfaction on the bounded queue, and async adaptors query stop tokens from sender attributes instead of receiver environments.",
      "**Premature Status Enumerator:** Welding non-blocking calls and `std::execution` senders into one bounded queue introduces a permanent busy-async status that permits indefinite producer starvation while P3669R5 is already addressing non-blocking scheduling for C++29.",
      "**Embedded Workload Mismatch:** Mandating sender support pulls `<execution>`, intrusive waiter lists, and stop-callback plumbing into the bounded queue while omitting freestanding support and forcing embedded callers to write custom allocators for static storage."
    ],
    "artworkCaption": "After twenty-four revisions across SG1, LEWG, and LWG, P0260R23 forces blocking threads, non-blocking callers, and `std::execution` senders through one bounded queue whose wording still fails its own concepts.",
    "artwork": "assets/artwork/p0260r23-artwork.jpg",
    "artworkAlt": "Graphite illustration of a pneumatic dispatch tube welded to three mismatched intakes above an overflowing BUSY bin, while an engineer measures a clean prototype beside R24 ledgers."
  },
  {
    "paperId": "P1040R12",
    "mailing": "2026-12",
    "paperTitle": "std::embed and #depend",
    "authors": [
      "JeanHeyd Meneide"
    ],
    "authorSlugs": [
      "jeanheyd-meneide"
    ],
    "groups": [
      "CWG",
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "reflection-and-compile-time",
    "categoryLabel": "Reflection & Compile-Time",
    "wg21Url": "https://wg21.org/mailing/2026-12/P1040R12/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p1040r12.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Eight Years In, std::embed Still Isn't Ready for Core and Library",
    "wireHeadline": "P1040R12 Brings std::embed to CWG and LWG With Wording Bugs and a Filesystem Oracle",
    "summary": "JeanHeyd Meneide's P1040R12 pairs `consteval` `std::embed` with `#depend` whitelists for dynamic compile-time resource loading, reaching CWG and LWG after a narrow 10-8-0-0-0 LEWG approval in Búzios. Leftover `noexcept` specifiers, broken exception wording, unpolled recursive globs, and a check-order filesystem oracle mean Core and Library should return the draft for revision.",
    "takeaways": [
      "**Filesystem existence oracle:** Because `std::embed` checks disk existence before validating `#depend`, a `consteval` try-catch loop can probe arbitrary paths on the build host by observing which catchable exception is thrown.",
      "**Contradictory specification wording:** Every `std::embed` overload in the header synopsis retains `noexcept`, which terminates constant evaluation on throw, alongside mismatched exception class definitions, unwrapped optional arithmetic, and broken `#depend` regular-expression rules.",
      "**Build and module seams:** P1040R12 keeps recursive `#depend` globs that EWG previously rejected 2-3-9-12-4 and confines `#depend` to the current translation unit until P1130, pushing reusable `consteval` helpers back into textual headers."
    ],
    "artworkCaption": "Switching `std::embed` to catchable `consteval` exceptions lets compile-time loaders probe fallback paths, yet checking disk before `#depend` turns that flexibility into a build-host filesystem oracle.",
    "artwork": "assets/artwork/p1040r12-artwork.jpg",
    "artworkAlt": "Graphite illustration of an archivist inspecting a crossed-out DRAFT ledger beside an untouched PERMIT book while a clerk slips past an open gate to probe archive drawers."
  },
  {
    "paperId": "P2728R17",
    "mailing": "2026-12",
    "paperTitle": "Unicode in the Library, Part 1: UTF Transcoding",
    "authors": [
      "Eddie Nolan"
    ],
    "authorSlugs": [
      "eddie-nolan"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "unicode-and-text",
    "categoryLabel": "Unicode & Text",
    "wg21Url": "https://wg21.org/mailing/2026-12/P2728R17/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p2728r17.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Eighteen Revisions In, C++ UTF Transcoding Still Has Real Seams",
    "wireHeadline": "C++29 UTF Transcoding Proposal P2728R17 Faces Subrange Bug and Input Debate in LEWG",
    "summary": "Eddie Nolan's P2728R17 brings lazy UTF-8, UTF-16, and UTF-32 transcoding views for C++29 to LEWG after clearing the Ranges and Unicode study groups unanimously. Before freezing the interface, LEWG must fix a silent data-corruption bug in subrange unwrapping and resolve Nolan's companion P4460R0 proposal to accept ordinary `char` inputs directly.",
    "takeaways": [
      "**Subrange unwrapping defect:** Collapsing an unsized subrange of a UTF-8 or UTF-16 view back to its base iterators ignores internal code-unit buffer offsets, silently turning an isolated high surrogate into an empty range or resurrecting a full emoji from a low surrogate.",
      "**Lazy view speed ceiling:** Per-element iterator overhead caps Nolan's experimental AVX2 view at 0.85 to 4.20 gigabytes per second against 8.0 to 60.4 for bulk simdutf, exposing the cost of earlier study-group votes that stripped out eager transcoding algorithms.",
      "**Strict input type friction:** Rejecting ordinary `char` text forces callers through casting adaptors that strip contiguity and depend on unadopted P3117 to stay borrowed ranges, and Nolan himself filed P4460R0 in the same mailing to accept `char` and wide characters directly."
    ],
    "artworkCaption": "Replacing `<codecvt>` with lazy UTF range views, P2728R17 brings safe pipeline transcoding to C++29 while exposing unfinished seams in subrange unwrapping, `char` inputs, and bulk SIMD speed.",
    "artwork": "assets/artwork/p2728r17-artwork.jpg",
    "artworkAlt": "Graphite illustration of a printing house where solid lead type passes through a CAST gate into a narrow BYPASS channel beside an idle wide proof press."
  },
  {
    "paperId": "P0085R5",
    "mailing": "2026-12",
    "paperTitle": "Oo... adding a coherent character sequence to begin octal-literals",
    "authors": [
      "Jolly Chen",
      "Axel Naumann",
      "Michael Jonker"
    ],
    "authorSlugs": [
      "jolly-chen",
      "axel-naumann",
      "michael-jonker"
    ],
    "groups": [
      "CWG",
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "c-compatibility",
    "categoryLabel": "C Compatibility",
    "wg21Url": "https://wg21.org/mailing/2026-12/P0085R5/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p0085r5.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Eleven Years Later, C++29 Adopts 0o Octals",
    "wireHeadline": "WG21 Adopts P0085R5 for C++29, Adding C2y 0o Prefix and Deprecating Leading-Zero Octals",
    "summary": "Adopted into C++29 eleven years after P0085R0's 2015 debut, P0085R5 by Jolly Chen, Axel Naumann, and Michael Jonker adds explicit \"0o\" and \"0O\" octal prefixes, updates `std::filesystem::perms`, and deprecates bare leading-zero octals other than \"0\". The change aligns C++ core syntax with C2y's N3353 while leaving `std::format` output and a required `std::from_chars` prefix carve-out to follow-up library work.",
    "takeaways": [
      "**Safe Core Adoption:** Adding \"0o\" and \"0O\" preserves existing C++ ABI and conforming code while giving MISRA-regulated projects a clear syntax for POSIX permission masks, though WG21 should follow N3353 in ruling out any future plan to reinterpret leading-zero literals as decimal.",
      "**Toolchain and Liaison Wins:** Clang 21 already accepts \"0o\" as a C++ extension and GCC 15 and 16 implemented it for C2y pending WG21 action, while the P0085 authors caught a C2y wording gap that spared \"000\" and secured an SG22 vote urging WG14 to deprecate multi-digit zero literals too.",
      "**Inverted Library Rebase Claim:** Although P0085R5 predicts `std::from_chars` will inherit \"0o\" parsing from `std::strtol` when C++ rebases onto C2y, `std::from_chars` accepts only unprefixed digits for an explicit base and will instead require an LWG carve-out rejecting \"0o\" and \"0O\" for base 8 alongside \"0x\" and \"0b\"."
    ],
    "artworkCaption": "After waiting eleven years for WG14's C2y N3353 to break the ice, P0085R5 gives C++29 explicit \"0o\" octal literals and `std::filesystem::perms` constants while deprecating silent leading-zero traps like \"042\".",
    "artwork": "assets/artwork/p0085r5-artwork.jpg",
    "artworkAlt": "Graphite illustration of an engineer fitting a 0O pressure gauge beside 0X and 0B above a flanged water main, with a padlocked valve and guarded counter."
  },
  {
    "paperId": "P0917R5",
    "mailing": "2026-12",
    "paperTitle": "Making operator?: overloadable",
    "authors": [
      "Matthias Kretz"
    ],
    "authorSlugs": [
      "matthias-kretz"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P0917R5/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p0917r5.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Seven Years Later, Overloadable Ternary Finally Compiles",
    "wireHeadline": "P0917R5 Brings Overloadable Ternary Back to EWG With a Dual-Mode GCC Prototype",
    "summary": "Matthias Kretz returns to EWG for C++29 with P0917R5 and a GCC prototype that makes `operator?:` overloadable via eager functions for `std::simd` blends and lazy `= default` rewrites for scalar types. Built-in operator priority shields existing code from lookup breakage, leaving EWG to tighten `static_cast` conversion rules, drop address-taking ABI baggage, and settle `std::common_type` interactions before wording begins.",
    "takeaways": [
      "**Dual evaluation modes:** P0917R5 pairs eager three-argument overloads for `std::simd` blends and expression templates with a `= default` rewrite for lazy scalar conditionals, while giving built-in ternary rules absolute priority to prevent P2600R0 lookup breakage.",
      "**Defaulted rewrite pitfalls:** Allowing code to take the address of a `= default` overload demands new ABI symbol mangling across GCC, Clang, MSVC, and EDG, while the prototype's `static_cast` synthesis punches through explicit conversion guards and breaks guaranteed copy elision.",
      "**Unsettled trait boundaries:** Non-defaulted overloads returning expression-template proxies can leak into `std::common_type`, and naming `std::common_type` in a defaulted `operator?:` return type risks infinite template recursion on unspecialized type pairs."
    ],
    "artworkCaption": "P0917R5 breaks a thirty-year ternary logjam by splitting `operator?:` into eager `std::simd` blends and lazy `= default` rewrites while shielding existing code behind built-in operator priority.",
    "artwork": "assets/artwork/p0917r5-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway yard where a locomotive passes beneath a BUILT-IN arch while an engineer with calipers inspects a DEFAULT switch below a freight trestle."
  },
  {
    "paperId": "P1962R1",
    "mailing": "2026-12",
    "paperTitle": "How can you be so certain?",
    "authors": [
      "Bjarne Stroustrup"
    ],
    "authorSlugs": [
      "bjarne-stroustrup"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P1962R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p1962r1.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Seven Years Later, Stroustrup's Question Cuts Both Ways",
    "wireHeadline": "Stroustrup Reissues 2019 Certainty Essay to Full WG21 After Failed C++26 Ballot",
    "summary": "Bjarne Stroustrup's P1962R1 adds a two-page preface to his unchanged 2019 P1962R0 essay for all 580 WG21 members after Búzios and the failed C++26 enquiry ballot. His critique of sponsor-driven features and self-selected straw polls fits ISO/IEC 14882, yet offering general maxims instead of verifiable deployment gates lets rival C++26 Contracts camps claim the same rulebook.",
    "takeaways": [
      "**Asymmetric Standardization Costs:** Employer-funded proposals concentrate narrow wins for their sponsors while spreading decades of ABI permanence, header ripple effects, and compile-time drag across the wider ecosystem, making self-selected subgroup straw polls a poor proxy for ISO consensus.",
      "**Competing Minimal Nucleus Claims:** P2900 authors who deferred virtual functions and postcondition captures to C++29 and National Bodies challenging fifty-six pages of draft wording and Búzios's P4451R2 patch both claim to follow Stroustrup's rulebook.",
      "**Proof Over Personal Certainty:** Backing a lightly vetted library Contracts counter-proposal in P4334R0 while calling `<=>` rushed despite clean GCC, Clang, and MSVC delivery underscores why WG21 needs multi-compiler and production field-testing gates before enquiry ballots."
    ],
    "artworkCaption": "Seven years after P1962R0, Bjarne Stroustrup's unchanged plea for humility returns to a 580-member committee deadlocked after Búzios's 90-to-41 Contracts vote and C++26's historic enquiry ballot failure.",
    "artwork": "assets/artwork/p1962r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of two rival masons pointing dividers at one shared treatise beside incompatible arch models, a suspended stone keystone, and a locked iron PROOF gate."
  },
  {
    "paperId": "P2481R3",
    "mailing": "2026-12",
    "paperTitle": "Forwarding reference to specific type/template",
    "authors": [
      "Barry Revzin",
      "Corentin Jabot",
      "Daveed Vandevoorde"
    ],
    "authorSlugs": [
      "barry-revzin",
      "corentin-jabot",
      "daveed-vandevoorde"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P2481R3/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p2481r3.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Putting Bounds on Template Parameters Works Until They Name Themselves",
    "wireHeadline": "P2481R3 Brings Bounded Template Parameters to EWG While Self-Reference Snags Deduction",
    "summary": "Barry Revzin, Daveed Vandevoorde, and Corentin Jabot bring P2481R3 to EWG after Búzios with a Clang prototype and core wording for colon-bound template parameters that rebase derived types in `std::optional` and `std::tuple`. Concrete, specialization, and pack bounds fix forwarding-reference over-deduction, whereas self-referential bounds can mint unnameable specializations and bounded overloads still await ABI mangling rules.",
    "takeaways": [
      "**Rebased forwarding deduction:** Binding a template parameter directly to a target type or class template specialization rebases derived arguments before the function body sees them, resolving private-inheritance shadowing for explicit object parameters and fixing rvalue reference conversion fallback in `std::tuple`.",
      "**Unnameable self-referential specializations:** Evaluating self-referential bounds against a synthetic reference during call deduction but against the raw template argument elsewhere causes explicit template arguments, explicit instantiations, and function-pointer conversions to reject valid specializations such as `std::string_view`.",
      "**ABI and mangling constraints:** Treating differently bounded template heads as distinct overloadable entities demands new Itanium and MSVC name-mangling rules, while changed symbol signatures and calling conventions confine `std::optional` and `std::tuple` adoption to new interfaces rather than ABI-stable standard library headers."
    ],
    "artworkCaption": "Moving forwarding-reference bounds onto the template head cleanly tames derived-type deduction in P2481R3, right up until self-referential bounds start minting specializations that explicit template arguments reject.",
    "artwork": "assets/artwork/p2481r3-artwork.jpg",
    "artworkAlt": "Graphite illustration of a minting workbench where a BOUND frame rebases rough bars, a looping press mints a blank medallion, and an EXPLICIT gate blocks it."
  },
  {
    "paperId": "P2726R1",
    "mailing": "2026-12",
    "paperTitle": "Better std::tuple Indexing",
    "authors": [
      "Zach Laine"
    ],
    "authorSlugs": [
      "zach-laine"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P2726R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p2726r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "One Character Shorter and Still Missing a Parenthesis",
    "wireHeadline": "P2726R1 Revives std::tuple Bracket Indexing for LEWG With Unfixed Wording Bugs",
    "summary": "Zach Laine's P2726R1 proposes `operator[]` on `std::tuple` using C++26's `std::cw` for left-to-right nested indexing, returning to LEWG after P2726R0 stalled at Issaquah in February 2023. The revision splits `std::tuple` from pairs, arrays, and subranges in the tuple protocol while submitting a three-line specification that misses a closing parenthesis and breaks `noexcept` and constraint parity with `std::get`.",
    "takeaways": [
      "**Protocol and array asymmetry:** Restricting `operator[]` to `std::tuple` keeps generic code on `std::get` for pairs and subranges, while standard arrays implicitly convert `std::cw` to an integer and turn out-of-bounds constants into runtime undefined behavior.",
      "**Wording and constraint bugs:** Adding a non-virtual member template to `std::tuple` preserves shipping toolchain ABIs, yet the proposed three-line specification misses a closing parenthesis, drops `noexcept`, triggers hard instantiation errors on invalid constant wrappers while accepting booleans and characters, and breaks derived-class forwarding.",
      "**Narrowed concision and governance:** Replacing P2725's literals with P2781R9's `std::cw` trims a fourteen-character `std::get` call to thirteen, forcing LEWG to revisit Issaquah's question of waiting for core-language `t[0]` indexing via P1045 while debugging uncompiled wording."
    ],
    "artworkCaption": "Swapping P2725's terse literals for C++26's `std::cw` leaves P2726R1 saving one keystroke over `std::get`, trading unified tuple-protocol symmetry for left-to-right bracket chaining on `std::tuple` alone.",
    "artwork": "assets/artwork/p2726r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a letterpress workshop where one type case breaks from four standard cases while a hand slides an unfinished proof beside a loose parenthesis slug."
  },
  {
    "paperId": "P2727R5",
    "mailing": "2026-12",
    "paperTitle": "std::iterator_interface",
    "authors": [
      "Zach Laine"
    ],
    "authorSlugs": [
      "zach-laine"
    ],
    "groups": [
      "LEWG",
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P2727R5/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p2727r5.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "When an Iterator Proposal Outruns Its Compiler",
    "wireHeadline": "P2727R5 Rebuilds std::iterator_interface Around Unfinished C++29 Token Injection",
    "summary": "Zach Laine's P2727R5 discards four years of CRTP and explicit-object base classes to rebuild `std::iterator_interface` as a C++29 metaclass annotation that injects members straight into user iterators. While class-completion injection resolves long-standing LEWG name-hiding and hidden-friend headaches, targeting LWG with uncompiled wording built on P4380R1's experimental token sequence injection outpaces the language.",
    "takeaways": [
      "**Unsettled Reflection Foundation:** P2727R5 asks LWG to review formal wording built on P4380R1's experimental token sequence injection, mixing rival interpolation syntaxes and calling a hidden-friend reflection query that remains unimplemented even on Compiler Explorer's prototype Clang branch.",
      "**Uncompiled Wording Defects:** The normative specification contains pervasive bugs, including uninterpolated single-letter type names in friend operators, `operator->` guards that skip proxy iterators, an unchecked `std::optional` dereference, and leftover P2727R4 adaptor helpers.",
      "**Freestanding Header Coupling:** Marking all three proposed classes freestanding inside `<iterator>` pulls `<meta>`, dynamically allocated vectors and strings, and standard exception objects into a foundational header relied on by embedded and regulated toolchains."
    ],
    "artworkCaption": "P2727R5 trades four years of base-class scaffolding in `std::iterator_interface` for C++29 member injection, outrunning the compilers and reflection queries needed to compile its own wording.",
    "artwork": "assets/artwork/p2727r5-artwork.jpg",
    "artworkAlt": "Graphite illustration of a bridge gantry lowering stone keystones beside discarded timber scaffolding, an unrolled blueprint, unfinished formwork, and heavy chains anchoring a plinth labeled BASE."
  },
  {
    "paperId": "P2758R6",
    "mailing": "2026-12",
    "paperTitle": "Emitting messages at compile time",
    "authors": [
      "Barry Revzin"
    ],
    "authorSlugs": [
      "barry-revzin"
    ],
    "groups": [
      "CWG",
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "reflection-and-compile-time",
    "categoryLabel": "Reflection & Compile-Time",
    "wg21Url": "https://wg21.org/mailing/2026-12/P2758R6/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p2758r6.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Compile-Time Diagnostics Still Have Three Loose Wires in P2758R6",
    "wireHeadline": "P2758R6 Reworks C++29 Compile-Time Diagnostics, Hits Tag and Header Snags",
    "summary": "In the December 2026 mailing, Barry Revzin's P2758R6 reworks C++29 compile-time printing, warnings, and errors after GCC 16 and Clang prototyping, moving a halting `consteval` error API into `<debugging>`. Promoted warnings that distort trial evaluation, exposition-only tag wrappers, and `<string_view>` coupling in freestanding `<debugging>` show it still needs LEWG design review.",
    "takeaways": [
      "**Trial Evaluation Hazard:** Promoting a compile-time warning to an error halts evaluation before later runtime operations run, turning a clean dynamic initializer into a build-breaking constant expression.",
      "**Unnameable Tag Wrappers:** Validating tags through an exposition-only `consteval` type blocks third-party `constexpr` wrappers from forwarding tag arguments cleanly, while the proposed tag character set permits empty strings and already diverges from GCC 16.",
      "**Freestanding Header Coupling:** Moving eight string-view overloads and constrained tag constructors into `<debugging>` pulls `<string_view>` and its transitive dependencies into a tiny freestanding C++26 header built for hardware debugger traps."
    ],
    "artworkCaption": "P2758R6 turns compile-time errors into an immediate `consteval` halt that preserves `std::format` diagnostics, yet the same halting rule misfires when trial evaluation meets warnings promoted to errors.",
    "artwork": "assets/artwork/p2758r6-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway signalman throwing a WARN HALT lever to stop a TRIAL trolley beside a locked tag case and crowded relay box."
  },
  {
    "paperId": "P2952R5",
    "mailing": "2026-12",
    "paperTitle": "Deduced return types for defaulted operator functions",
    "authors": [
      "Arthur O'Dwyer",
      "Matthew Taylor"
    ],
    "authorSlugs": [
      "arthur-odwyer",
      "matthew-taylor"
    ],
    "groups": [
      "CWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P2952R5/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p2952r5.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Defaulted Operators Finally Get Auto, Before Any Compiler Has Tried It",
    "wireHeadline": "WG21 Adopts Deduced Return Types for C++29 Defaulted Operators Ahead of Prototypes",
    "summary": "Adopted at Búzios for C++29, Arthur O'Dwyer and Matthew Taylor's P2952R5 extends `auto` and `auto&` return types from `operator<=>` to defaulted assignment, comparison, and postfix increment and decrement operators, keeping binary interfaces intact. Even so, the wording ships ahead of compiler prototypes as GCC, Clang, EDG, and MSVC still diverge across existing C++20 defaulted operators.",
    "takeaways": [
      "**Strict placeholder deduction:** Deduced return types must match the exact return type mandated for each defaulted operator, keeping triviality traits and mangled symbols intact while still requiring `auto&` rather than bare `auto` on assignment.",
      "**Major toolchain divergence:** Testing seventeen corner cases across GCC 16, Clang 23, EDG 6.9, and MSVC exposed internal compiler errors, silent `noexcept` bugs, and conflicting `operator<=>` diagnostics before any compiler prototyped P2952R5.",
      "**Stricter comparison categories:** A small breaking change requires every defaulted `operator<=>` to return one of the three standard comparison category types and replaces the CWG 3207 resolution so deleted placeholder declarations still deduce strong ordering."
    ],
    "artworkCaption": "P2952R5 brings `auto` and `auto&` return-type deduction to C++29's defaulted operators while preserving binary compatibility, leaving four diverging compiler front ends to turn unprototyped wording into uniform behavior.",
    "artwork": "assets/artwork/p2952r5-artwork.jpg",
    "artworkAlt": "Graphite illustration of an assay bench holding a sealed drawing, a placeholder cylinder in an AUTO gauge, a shuttered three-slot bar, and four discordant balance scales."
  },
  {
    "paperId": "P2989R4",
    "mailing": "2026-12",
    "paperTitle": "A Simple Approach to Universal Template Parameters",
    "authors": [
      "Corentin Jabot",
      "Gašper Ažman"
    ],
    "authorSlugs": [
      "corentin-jabot",
      "gasper-azman"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P2989R4/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p2989r4.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Universal Template Parameters Are Simple Until Expressions Walk In",
    "wireHeadline": "P2989R4 Narrows Universal Template Parameters to Forwarding Amid Type and ABI Gaps",
    "summary": "Corentin Jabot and Gašper Ažman's P2989R4 narrows P1985R3 so a `universal template` parameter only forwards arguments into other templates, arriving after Búzios with updated examples beside untouched R3 wording. Before EWG sends the C++29 proposal to Core, it needs four wording and trait fixes plus a clear ABI answer on symbolic deferred template arguments splitting `constexpr` type identity.",
    "takeaways": [
      "**Forwarding-Only Scope Cut:** Restricting `universal template` parameters to template-argument forwarding avoids expression-parser disambiguation while unblocking `std::ranges::to` for inline-capacity containers, generic allocator rebinding, and mixed-kind specialization traits.",
      "**Type Identity and ABI:** Symbolic deferred template arguments turn equal `constexpr` variables, parenthesized expressions, and integer literals into distinct specialization types while addressing cross-vendor mangling in just two Itanium ABI sentences.",
      "**Wording and Compiler Gaps:** Untouched R3 wording clashes with R4's `decltype(auto)` and variable-template traits and specifies deferred matching only for partial specializations, while C++26 prerequisite P2841R7 remains partial even in Clang 22."
    ],
    "artworkCaption": "P2989R4 routes types and templates cleanly through `universal template` forwarding until unparenthesized variable expressions trigger symbolic deferred arguments that split `constexpr` type identity across C++ ABIs.",
    "artwork": "assets/artwork/p2989r4-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway switching yard where a sealed SYMBOL crate jams a FORWARD turnout, splitting four identical iron ingots into four separate ABI granite arches."
  },
  {
    "paperId": "P3116R1",
    "mailing": "2026-12",
    "paperTitle": "Policy for explicit",
    "authors": [
      "Zach Laine"
    ],
    "authorSlugs": [
      "zach-laine"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3116R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3116r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Policy for Explicit That Missed the Hard Part",
    "wireHeadline": "P3116R1 Pitches LEWG SD-9 Explicit Policy Built on Pre-C++11 Conversion Claims",
    "summary": "Zach Laine's P3116R1 proposes three SD-9 rules for LEWG on `explicit` `bool` conversions, unary constructors, and tag types while still requesting a copy-and-move poll passed 15 to 0 in June 2024. Because R1 rests on pre-C++11 multi-argument conversion claims and a vague \"fundamentally the same\" rule, adopting it would relocate rather than settle wrapper debates.",
    "takeaways": [
      "**Braced list conversions:** Copy-list-initialization has implicitly converted braced lists through non-`explicit` zero-argument and multi-argument constructors since C++11, which is why nullary `explicit` enforces tag safety at compile time and why P1976R2 made two-argument fixed-extent `std::span` constructors conditionally `explicit` to prevent undefined behavior.",
      "**Generic wrapper constructors:** Vocabulary wrappers such as `std::pair`, tuples, `std::optional`, and expected types rely on conditional `explicit` across nullary, unary, and multi-argument constructors to mirror their wrapped types, making conditional `explicit` guidance essential for any workable SD-9 policy.",
      "**Testable conversion criteria:** Replacing P1655R0's four concrete checks for data preservation, low cost, non-throwing execution, and memory safety with P3116R1's \"fundamentally the same\" phrasing violates P2267R1's clarity bar and leaves everyday string, view, and pointer conversions open to debate."
    ],
    "artworkCaption": "Aimed at giving LEWG its second standing policy in SD-9, P3116R1 trades P1655R0's testable `explicit` checklist for \"fundamentally the same\" prose and pre-C++11 braced-conversion assumptions.",
    "artwork": "assets/artwork/p3116r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of an inspector bolting a narrow explicit chute while paired crates roll through unguarded arches past discarded precision gauges toward two debating appraisers."
  },
  {
    "paperId": "P3117R2",
    "mailing": "2026-12",
    "paperTitle": "Extending Conditionally Borrowed",
    "authors": [
      "Zach Laine",
      "Barry Revzin",
      "Jonathan Müller"
    ],
    "authorSlugs": [
      "zach-laine",
      "barry-revzin",
      "jonathan-muller"
    ],
    "groups": [
      "LEWG",
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3117R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3117r2.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "P3117R2 Keeps the ABI Intact and Trips Over Its Own Wording",
    "wireHeadline": "P3117R2 Lands ABI-Safe Borrowed transform_view Design With Four Wording Bugs",
    "summary": "Following LEWG approval in Brno, P3117R2 by Zach Laine, Barry Revzin, and Jonathan Müller adds C++29 wording making `transform_view` conditionally satisfy `borrowed_range` for empty, trivial callables while keeping iterator layout intact. Four specification bugs in twenty lines of wording and an unresolved `constexpr` dangling-pointer hazard mean the paper needs another pass before LWG schedules it.",
    "takeaways": [
      "**Preserved Iterator ABI:** To avoid breaking libstdc++, libc++, and MSVC STL layouts, P3117R2 keeps the parent-view pointer inside `transform_view` iterators and constructs empty, trivial callables on the fly during dereference, benefiting stateless functors and captureless lambdas while excluding function pointers.",
      "**Four Wording Defects:** The twenty-line specification drops a template parameter from the `borrowed_range` specialization, writes a boolean trait as a type alias, invokes a non-`const` rvalue temporary instead of a `const`-matching lvalue callable, and leaves `noexcept` checking the parent view.",
      "**Dangling Pointer Hazards:** Retaining the address of a destroyed temporary `transform_view` inside a borrowed iterator risks use-after-free across mixed C++20 and C++29 translation units and blocks returning borrowed subranges into `constexpr` variables."
    ],
    "artworkCaption": "P3117R2 preserves `transform_view` iterator ABI by constructing empty callables on dereference, leaving a dormant parent pointer inside borrowed iterators while four wording bugs await LWG cleanup.",
    "artwork": "assets/artwork/p3117r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of a watchmaker lowering a stamped hollow ring into an ABI-labeled watch movement beside a marked specification sheet and a CONST boundary gauge."
  },
  {
    "paperId": "P3216R6",
    "mailing": "2026-12",
    "paperTitle": "views::slice",
    "authors": [
      "Hewill Kang"
    ],
    "authorSlugs": [
      "hewill-kang"
    ],
    "groups": [
      "SG9",
      "LEWG",
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3216R6/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3216r6.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Two Years of Committee Detour to End Up Back at Twenty Lines",
    "wireHeadline": "WG21 Adopts P3216R6 for C++29, Building views::slice from Drop and Take Adaptors",
    "summary": "Adopted for C++29 in Búzios on a unanimous 8-0-0 Library Working Group vote, Hewill Kang's P3216R6 defines `views::slice` through `views::drop` and `views::take` after discarding a dedicated view class explored in earlier revisions. Reusing those adaptors keeps standard-library ABIs lean and preserves flat return-type collapses, though negative or inverted indices still trigger undefined behavior or corrupt bounds.",
    "takeaways": [
      "**Implementation Over Sunk Cost:** Prototyping the SG9-requested slice class in libstdc++ matched `views::drop` and `views::take` on runtime performance and sentinel design, prompting Hewill Kang to scrap two years of custom wording in R4 and win strong LEWG support.",
      "**Shared Adaptor Machinery:** Defining `views::slice` through `views::drop` and `views::take` reuses existing freestanding machinery across libstdc++, libc++, and MSVC STL, preserves flat return types on `std::string_view`, spans, and `std::optional`, and introduces the first standard range adaptor taking two extra arguments.",
      "**Inverted Slice Precondition Trap:** Passing end minus start directly to `views::take` leaves negative or inverted indices unguarded alongside LWG 4214, triggering undefined behavior on `std::vector`, corrupt pointer bounds on `std::string_view`, or populated results on `std::optional` instead of an empty range."
    ],
    "artworkCaption": "After a two-year SG9 detour into a custom view class, Hewill Kang's P3216R6 entered C++29 in Búzios as a thirty-seven-line composition of `views::drop` and `views::take`.",
    "artwork": "assets/artwork/p3216r6-artwork.jpg",
    "artworkAlt": "Graphite illustration of a drafting table where DROP and TAKE stops bracket a scale, beside a crate of discarded gears and steel dividers tearing paper."
  },
  {
    "paperId": "P3411R7",
    "mailing": "2026-12",
    "paperTitle": "`any_view`",
    "authors": [
      "Hui Xie",
      "S. Levent Yilmaz",
      "Louis Dionne",
      "Patrick Roberts"
    ],
    "authorSlugs": [
      "hui-xie",
      "s-levent-yilmaz",
      "louis-dionne",
      "patrick-roberts"
    ],
    "groups": [
      "SG9",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3411R7/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3411r7.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "C++29 Adopts `any_view` While Its Vtable Can Still Move",
    "wireHeadline": "WG21 Adopts P3411R7 Type-Erased any_view Into C++29 Working Draft at Búzios",
    "summary": "Adopted into the C++29 working draft at Búzios, P3411R7 adds `any_view`, an owning type-erased wrapper that passes range pipelines across translation-unit boundaries instead of copying elements into a temporary `std::vector`. Six December LWG issues quickly tested the fresh wording, giving standard library maintainers two years to patch edge-case constraints before locking down ABI-sensitive vtable layouts.",
    "takeaways": [
      "**Vtable Versus Allocation:** Although three indirect calls per step make `any_view` 8.6 times slower than raw integer vector iteration on Clang 20 with libc++, avoiding temporary `std::vector` string copies makes it three times faster on returns and four times faster on function arguments.",
      "**Empty View After Move:** SG9 voted seven-to-two in Sofia to require a moved-from `any_view` to act as a valid empty view, forcing implementations to swap in a dummy vtable or check for null pointers when potentially throwing moves or oversized views allocate on the heap.",
      "**Six Early LWG Issues:** Hewill Kang's December review uncovered six wording defects, including a borrowed-range dangling hole in LWG 4652 and a flawed similar-types conversion rule in LWG 4655, while libstdc++, libc++, and MSVC STL still have two years to settle their vtable layouts."
    ],
    "artworkCaption": "Adopted at Búzios in P3411R7, `any_view` trades three indirect calls per step for clean translation-unit boundaries while giving C++29 library implementers two years to harden its vtable contract.",
    "artwork": "assets/artwork/p3411r7-artwork.jpg",
    "artworkAlt": "Graphite illustration of two waterworks engineers adjusting a sliding three-lever dispatch block over wet concrete while an enclosed pipe crosses a stone boundary past unused buckets."
  },
  {
    "paperId": "P3568R4",
    "mailing": "2026-12",
    "paperTitle": "break label; and continue label;",
    "authors": [
      "Jan Schultke"
    ],
    "authorSlugs": [
      "jan-schultke"
    ],
    "groups": [
      "CWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3568R4/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3568r4.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Labeled Loops Arrive in C++29, One Step Ahead of C",
    "wireHeadline": "WG21 Adopts P3568R4 Labeled Break and Continue With Relaxed Label Rules for C++29",
    "summary": "Adopted at Búzios for the C++29 working draft, Jan Schultke's P3568R4 adds C2y-compatible labeled `break` and `continue` statements while moving label-uniqueness restrictions onto `goto` alone. The change closes control-flow gaps in `constexpr` evaluation and C++26 expansion statements, though WG21 moved ahead of WG14 and current compilers on duplicate loop labels.",
    "takeaways": [
      "**Structured loop exits:** Labeled `break` and `continue` jump cleanly out of nested loops, `switch` blocks, and C++26 expansion statements during `constexpr` evaluation, aided by a CWG fix narrowing the expansion-statement label ban to `goto` targets.",
      "**Relaxed label scoping:** Functions may now reuse label names across loops and macro expansions because `break` and `continue` bind to the innermost matching enclosing statement, while `goto` to any duplicated label remains ill-formed.",
      "**Toolchain and C2y gap:** GCC and Clang already implement the N3355 labeled-jump core, yet C++29 adopts N3658's duplicate-label relaxation ahead of both shipping compilers and the C2y working draft."
    ],
    "artworkCaption": "Twelve years after rejecting labeled `break` and `continue` at Rapperswil, WG21 adopted C2y's N3355 syntax at Búzios and went one step further by freeing loop labels from function-wide uniqueness.",
    "artwork": "assets/artwork/p3568r4-artwork.jpg",
    "artworkAlt": "Graphite illustration of concentric railway loops crossed by a bypass switch, with matching OUTER markers, an open padlock, a chained spur, and a gapped stone viaduct."
  },
  {
    "paperId": "P3574R1",
    "mailing": "2026-12",
    "paperTitle": "Constexpr Callables",
    "authors": [
      "Steve Downey"
    ],
    "authorSlugs": [
      "steve-downey"
    ],
    "groups": [
      "LEWG",
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "reflection-and-compile-time",
    "categoryLabel": "Reflection & Compile-Time",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3574R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3574r1.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Two Years Later, P3574R1 Still Hasn't Compiled Its Own Idea",
    "wireHeadline": "P3574R1 Expands C++29 Constexpr Callable Proposal as Owning Wrappers Face Heap Limits",
    "summary": "Steve Downey's P3574R1 returns after nearly twenty-three months for C++29 LEWG and LWG review with fifteen pages of `constexpr` wording covering `std::move_only_function`, `std::copyable_function`, and newly the call operator of `std::function_ref`. While non-owning `std::function_ref` already works on trunk, preserving shipping binary layouts forces the owning wrappers onto `if consteval` heap allocation, confining non-empty instances to local compile-time functions.",
    "takeaways": [
      "**Freestanding Call Operator:** Marking the `std::function_ref` call operator as `constexpr` builds cleanly on C++26 void-pointer casts from P2738R1 as verified on LLVM trunk, though its forwarding constructor still needs a constraint against plain function references.",
      "**Transient Heap Lifetime:** Preserving frozen small-object byte buffers in GCC and MSVC forces `std::move_only_function` and `std::copyable_function` to heap-allocate callables behind `if consteval`, which restricts non-empty wrappers to transient lifetimes inside compile-time functions because constant-evaluated allocations must be freed before evaluation ends.",
      "**Feature Macros and Prototypes:** P3574R1 keeps existing feature-test macros at their C++23 and C++26 values across staggered compiler rollouts and ships as bare wording, giving LEWG reason to split out `std::function_ref` with a macro bump and require a working library branch for the owning wrappers."
    ],
    "artworkCaption": "Non-owning `std::function_ref` crosses cleanly into constant evaluation through C++26 void-pointer casts, while `std::move_only_function` and `std::copyable_function` must detour around frozen small-object byte buffers onto transient compile-time heap allocations.",
    "artwork": "assets/artwork/p3574r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a light railway handcar crossing a stone viaduct while two heavy freight wagons stall at an ABI buffer beside a dismantled TEMP timber siding."
  },
  {
    "paperId": "P3625R3",
    "mailing": "2026-12",
    "paperTitle": "type_is_one_of",
    "authors": [
      "Michael Florian Hava"
    ],
    "authorSlugs": [
      "michael-florian-hava"
    ],
    "groups": [
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3625R3/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3625r3.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Twenty-One Months to Name Two Lines of Code",
    "wireHeadline": "P3625R3 Returns to LWG for C++29 After Naming Debate Glosses Over Subsumption",
    "summary": "Michael Florian Hava's P3625R3 proposes adding `type_is_one_of` and `type_is_not_one_of` to `<concepts>` for C++29, returning to LWG after Croydon, Brno, and Búzios debates replaced his \"either\" and \"neither\" names. Beneath the settled spelling, pack folding and concept negation forfeit the overload subsumption that handwritten `same_as` constraints provide.",
    "takeaways": [
      "**Overload Subsumption Mismatch:** Folding `same_as` over a type pack produces a fold-expanded constraint even under P2963R3, causing call ambiguity alongside narrower `same_as` or `type_is_one_of` overloads where the Tony table's handwritten disjunctions resolve cleanly.",
      "**Opaque Negation Wording:** Defining `type_is_not_one_of` directly in the `<concepts>` synopsis as the negation of `type_is_one_of` creates a single atomic constraint that halts normalization, weakens failure diagnostics, and breaks with the header's \"see below\" clause convention.",
      "**Premature Obsolescence Risk:** Baking the word \"type\" into the consensus names restricts the facility to concrete types just as P2989R4 advances universal template parameters capable of mixing types and concepts, a warning Hava included in P3625R2 and cut from P3625R3."
    ],
    "artworkCaption": "Twenty-one months of committee ping-pong across Croydon, Brno, and Búzios settled `type_is_one_of` for `<concepts>`, leaving pack-fold subsumption and opaque negation for LWG to weigh.",
    "artwork": "assets/artwork/p3625r3-artwork.jpg",
    "artworkAlt": "Graphite illustration of a stonecutter chiseling ONE OF into granite beside a NOT brick wall, stalled locomotives at a junction, and a track comparison easel."
  },
  {
    "paperId": "P3642R8",
    "mailing": "2026-12",
    "paperTitle": "Carry-less product: std::clmul",
    "authors": [
      "Jan Schultke"
    ],
    "authorSlugs": [
      "jan-schultke"
    ],
    "groups": [
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "numerics-and-performance",
    "categoryLabel": "Numerics & Performance",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3642R8/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3642r8.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Carry-less multiplication enters C++29 with a few loose ends",
    "wireHeadline": "WG21 adopts P3642R8 carry-less multiplication for C++29, freezing shared widening ABI",
    "summary": "Adopted at the November 2026 Búzios plenary for C++29, Jan Schultke's P3642R8 adds freestanding `std::clmul` and `std::widening_clmul` to `<numeric>` alongside non-widening `<simd>` overloads. While scalar calls lower directly to hardware instructions, introducing `std::wide_result` freezes a shared widening return type's ABI across standard libraries years ahead of general widening arithmetic.",
    "takeaways": [
      "**Early ABI lock-in:** Replacing `std::wide_result` public fields with accessors after Brno lets libraries match native endianness, yet standardizing the shared type ahead of P3161 freezes its ABI while letting each implementation pick 8-byte or 16-byte alignment.",
      "**SIMD hardware mismatch:** Because vector units like x86-64 VPCLMULQDQ widen 64-bit lanes to 128 bits, non-widening `<simd>` overloads force 64-bit x86-64 vectors to discard half their bits and 16-bit or 32-bit lanes to fall back to software, while vectorized CRC and AES-GCM still require the upper 64 bits.",
      "**Búzios wording snags:** Early C++29 cleanup needs to include `<compare>` in `<numeric>`, fix a swapped TeX summation index in a drafting note, and align `std::wide_result` three-way comparison with little-endian member reordering."
    ],
    "artworkCaption": "P3642R8 replaces conditional compilation ladders with freestanding `std::clmul` in `<numeric>`, while freezing `std::wide_result` as a shared ABI vocabulary type years ahead of general widening arithmetic.",
    "artwork": "assets/artwork/p3642r8-artwork.jpg",
    "artworkAlt": "Graphite illustration of a foundry floor where a machinist installs a CLMUL gear beside discarded ladders while engineers clamp a WIDE mold on unequal blocks."
  },
  {
    "paperId": "P3669R5",
    "mailing": "2026-12",
    "paperTitle": "Non-Blocking Support for `std::execution`",
    "authors": [
      "Detlef Vollmann"
    ],
    "authorSlugs": [
      "detlef-vollmann"
    ],
    "groups": [
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3669R5/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3669r5.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "P3669R5 Confuses Non-Blocking With Signal-Safe",
    "wireHeadline": "P3669R5 Hits LWG With Signal-Safety Contradictions and C++26 run_loop ABI Risks",
    "summary": "Detlef Vollmann's P3669R5 adds `try_schedule`, `try_scheduler`, and `would_block_t` to `std::execution` for C++29, reaching LWG after LEWG forwarded it from Brno in June 2026. Because the draft pairs mutex rationale with an unconditional signal-safety mandate, threatens C++26's `run_loop` ABI, and ships ill-formed wording, it belongs back in SG1 and LEWG.",
    "takeaways": [
      "**Signal Safety Contradiction:** Mutex try-locks avoid blocking yet risk deadlock or corrupted state inside signal handlers, and even lock-free queues hit condition-variable fallbacks behind atomic notifications on non-Linux libstdc++ and older Windows MSVC STL targets as documented in P3255R3.",
      "**Standard Library ABI Trap:** Turning C++26's `run_loop` scheduler into a `try_scheduler` with a one-word diff corners vendors using mutexes or atomic waits into C++29 layout breaks, spin loops, or spurious `would_block_t` failures, while single-shot operation states force callers to retry via placement new.",
      "**Uncompilable Wording at LWG:** The `try_scheduler` concept arrives with syntax errors, undeclared constraint parameters, and an outdated P3940R0 tag convention, alongside a mechanical Brno LEWG edit that demands a compile-time error whenever two runtime scheduler handles compare unequal."
    ],
    "artworkCaption": "Bridging asynchronous signal handlers into `std::execution` hits a hard systems wall when P3669R5 treats non-blocking mutex try-locks and sleeping `run_loop` queues as unconditionally signal-safe.",
    "artwork": "assets/artwork/p3669r5-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway signal box where NON-BLOCKING and SIGNAL-SAFE levers jam interlocking rods beside a ringing bell, a turntable locomotive, and a drafting lectern."
  },
  {
    "paperId": "P3861R1",
    "mailing": "2026-12",
    "paperTitle": "Pragmatic approach to standard structural types",
    "authors": [
      "Corentin Jabot"
    ],
    "authorSlugs": [
      "corentin-jabot"
    ],
    "groups": [
      "EWG",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3861R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3861r1.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Five Standard Types Walk Into a Revised DIS",
    "wireHeadline": "WG21 Votes P3861R1 Stopgap Into Revised C++26 Draft for Structural Standard Types",
    "summary": "Corentin Jabot's P3861R1 makes `std::string_view`, `std::span`, `std::tuple`, `std::optional`, and `std::variant` structural types usable as non-type template arguments. Revived in Búzios for the revised C++26 Draft International Standard under comment FI-096 after user-type designs failed, the unimplemented allowlist exposes private library layouts to linker mangling while locking out third-party libraries.",
    "takeaways": [
      "**Frozen Private ABIs:** Bypassing access checks via an internal compiler attribute bakes private bases, unions, and helper members from libstdc++, libc++, and the MSVC standard library permanently into mangled user template symbols.",
      "**Standardized Before Implementation:** WG21 reversed a March rejection during Búzios DIS resolution and expanded P3861R1 to `std::optional` and `std::variant` in twenty-four hours, voting it in before GCC, libstdc++, or Clang wired up support.",
      "**Narrow Allowlist Scope:** The five-type allowlist leaves user libraries like mp-units bound by the public-member rule while `std::string_view` template arguments still reject direct string literals and compare pointer identity rather than characters."
    ],
    "artworkCaption": "Revived as a last-minute C++26 ballot stopgap, P3861R1 admits five standard types as non-type template arguments at the cost of freezing their private layouts into permanent ABI history.",
    "artwork": "assets/artwork/p3861r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a foundry casting bed labeled ABI where molten metal hardens five exposed clockwork mechanisms rushed beneath a STOPGAP shutter past a locked iron gate."
  },
  {
    "paperId": "P3935R4",
    "mailing": "2026-12",
    "paperTitle": "Rebasing <cmath> on C23",
    "authors": [
      "Jan Schultke"
    ],
    "authorSlugs": [
      "jan-schultke"
    ],
    "groups": [
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "c-compatibility",
    "categoryLabel": "C Compatibility",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3935R4/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3935r4.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Finishing the C23 Math Rebase Without Breaking Old C++",
    "wireHeadline": "P3935R4 Brings C23 Math Additions to LWG Alongside Risky Parameter Rewrites",
    "summary": "Jan Schultke's P3935R4 brings C23's binary floating-point additions into `<cmath>` as `constexpr`, reaching LWG after LEWG trimmed explicit-width suffixes and narrow rounding functions in Búzios. Before C++29 adopts the rebase, LWG must confront a `const&` parameter rewrite of `std::isnan` and existing classification and comparison functions that breaks `volatile` callers, alongside rushed R4 wording seams.",
    "takeaways": [
      "**Reference Parameter Breakage:** Switching `std::isnan`, its classification siblings, and six quiet comparison functions from value parameters to `const&` rejects `volatile` arguments at compile time, alters mangled signatures across module boundaries, and still routes x87 prvalues and packed fields through temporaries.",
      "**Rushed Specification Seams:** Hurried post-Búzios edits omitted the signaling-NaN payload setter from the `<cmath>` synopsis, left placeholder overload rules unadapted for `const&` and pointer parameters, inserted an unexplained long-double alias, and retained R3 narrow-rounding text.",
      "**Uneven Runtime Coverage:** GNU libc 2.43 stands alone among mainstream C runtimes in delivering the full double-precision C23 set while MSVC, Apple, musl, and LLVM trail behind, leaving vendors reliant on the separate `constexpr` feature-test bump to stage rollout."
    ],
    "artworkCaption": "Finishing C++29's `<cmath>` renovation onto C23 weighs 32-bit x87 signaling-NaN preservation against breaking existing `volatile` callers through P3935R4's quiet `const&` signature rewrite.",
    "artwork": "assets/artwork/p3935r4-artwork.jpg",
    "artworkAlt": "Graphite illustration of a waterworks engineer tightening a rigid clamp beneath a glass gauge between C17 and C23 pipes while a corrugated VOLATILE standpipe fails to couple."
  },
  {
    "paperId": "P3955R3",
    "mailing": "2026-12",
    "paperTitle": "It's Scopes All the Way Down",
    "authors": [
      "Robert Leahy"
    ],
    "authorSlugs": [
      "robert-leahy"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3955R3/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3955r3.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Async RAII Has the Right Idea and a Seven-Paper Basement",
    "wireHeadline": "LEWG Reviews P3955R3 Async RAII Senders Built on Seven Prerequisite Papers",
    "summary": "Robert Leahy's P3955R3 brings asynchronous RAII to `std::execution` via composable scope senders, reaching LEWG in R3 after a six-voter SG1 poll in Búzios. Though the model cleanly ties async teardown to lexical scopes, its wording contains compile-time defects, forwards triggered stop tokens to cleanup senders, and depends on seven unstandardized prerequisite papers.",
    "takeaways": [
      "**Unshielded Cancellation Cleanup:** While `within` and `lifetime` cleanly handle move-only scope entry and in-place operation-state storage, `within` forwards the caller's environment unmodified to the exit sender, passing an already-triggered stop token straight into cleanup when a body cancels.",
      "**Seven-Paper Prerequisite Stack:** Adopting the normative wording as written requires fixing multiple compile-time defects across `within`, `lifetime`, and the synchronous adapter, approving seven unstandardized Leahy papers plus LWG 4502, and wiring `<meta>` reflection into `std::execution` via P4357.",
      "**Thin SG1 Forwarding Vote:** SG1 sent P3955R2 upstream from Búzios with just six voters including the author, leaving LEWG to weigh seven open design polls and a lone stdexec prototype as an architectural blueprint rather than finished wording."
    ],
    "artworkCaption": "P3955R3 pairs clean asynchronous scope entry and teardown in `std::execution` with a precarious foundation of seven unstandardized prerequisite papers, `<meta>` reflection coupling, and unshielded cancellation cleanup.",
    "artwork": "assets/artwork/p3955r3-artwork.jpg",
    "artworkAlt": "Graphite illustration of two craftsmen passing a key beneath nested stone arches labeled EXIT, an unshielded STOP rod piercing right, and tiered timber scaffolding underneath."
  },
  {
    "paperId": "P3999R0",
    "mailing": "2026-12",
    "paperTitle": "tail_return",
    "authors": [
      "Robert Leahy"
    ],
    "authorSlugs": [
      "robert-leahy"
    ],
    "groups": [
      "EWGI",
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P3999R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3999r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Tail Calls That Clean Up First Still Have to Survive the Linker",
    "wireHeadline": "P3999R0 Proposes RAII-Aware Guaranteed Tail Calls for C++ Despite Steep ABI Hurdles",
    "summary": "Submitted for EWGI and EWG in the December 2026 post-Búzios mailing, Robert Leahy's P3999R0 proposes `tail_return`, `try_tail_return`, and a callee-pops attribute so `std::execution` and RAII code get guaranteed tail calls after local destructors run. Before advancing, the design must resolve broken attribute ignorability, constructor ABI collisions, and dynamic-linker barriers left untested by its x86-64 GCC prototype.",
    "takeaways": [
      "**Clean RAII Lifetimes:** Evaluating arguments and destroying caller locals and parameters before jumping lets `tail_return` support ordinary RAII objects while framing bounded memory through implementation limits that satisfy CWG2454.",
      "**Broken Attribute Ignorability:** Because both new statements can appear only inside tail-callable functions, ignoring the callee-pops attribute makes `try_tail_return` ill-formed instead of falling back cleanly and risks silent calling-convention mismatches across translation units.",
      "**Platform ABI Collisions:** Fixed-offset companion entry points fail across shared-library thunks, linker veneers, and hardware branch-target enforcement, while void tail calls inside constructors clobber returned object pointers on MSVC and 32-bit ARM EABI."
    ],
    "artworkCaption": "Cleaning up a caller's RAII frame before `tail_return` solves the abstract-machine lifetime puzzle, only to collide with calling conventions, constructor return registers, and dynamic-linker stubs below.",
    "artwork": "assets/artwork/p3999r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a worker throwing a switch tagged OPTIONAL as an empty rail flatcar, stripped of crates and chains, dead-ends against a stone abutment marked LINKER."
  },
  {
    "paperId": "P4001R0",
    "mailing": "2026-12",
    "paperTitle": "Completion Is a Return",
    "authors": [
      "Robert Leahy"
    ],
    "authorSlugs": [
      "robert-leahy"
    ],
    "groups": [
      "SG1",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4001R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4001r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Tail-Calling Senders Before the Calling Convention Exists",
    "wireHeadline": "P4001R0 Ties Stack-Safe Sender Completions to an Unproven Core Tail-Call ABI",
    "summary": "Robert Leahy's P4001R0 asks SG1 and LEWG to make the four core `std::execution` customization points tail-callable via companion proposal P3999R0 so inline sender chains unwind the call stack. Adopting this initial revision breaks valid C++26 receivers relying on temporary-creating conversions and bets binary compatibility on a new calling convention tested only in an unlinked GCC prototype.",
    "takeaways": [
      "**C++26 Compatibility and Layout:** While tail-equivalence wording fixes a real specification gap and releases local guards early, the narrow fallback breaks valid C++26 receivers using temporary conversions or default arguments and forces future adapters to store intermediate `set_value` results inside larger operation states.",
      "**Calling Convention ABI Risk:** Supporting cross-signature `tail_return` dispatch across System V x86-64, Windows x64, AArch64, and RISC-V requires every vendor to ship a new callee-pops, callee-destroys calling convention, setting up a mixed-standard C++26 and C++29 linker trap across translation units.",
      "**Sequencing and Prototype Gaps:** With P3999R0 still awaiting review on CWG2454 stack-depth guarantees and WG14 TS 25007 compatibility, and backed so far only by an unlinked x86-64 GCC and stdexec prototype, P4001R0 serves best as a motivating case for EWG and compiler vendors rather than an immediate library change."
    ],
    "artworkCaption": "Turning `std::execution` completions into guaranteed tail returns can finally stop inline sender chains from overflowing the stack, once compiler vendors build the cross-platform calling convention P4001R0 depends on.",
    "artwork": "assets/artwork/p4001r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a crane hoisting a RETURN roof truss onto four piers over an empty ABI foundation pit beside unwinding crates, swollen chests, and discarded brackets."
  },
  {
    "paperId": "P4003R4",
    "mailing": "2026-12",
    "paperTitle": "A Minimal Coroutine Execution Model",
    "authors": [
      "Vinnie Falco",
      "Steve Gerbino",
      "Mungo Gill"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "steve-gerbino",
      "mungo-gill"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4003R4/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4003r4.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "When a Coroutine Proposal Decides to Ask for Nothing",
    "wireHeadline": "P4003R4 Pulls Straw Poll, Shifts Coroutine Execution Model to Informational Record",
    "summary": "Vinnie Falco, Steve Gerbino, and Mungo Gill pulled their straw poll in December 2026, turning P4003R4 into an informational record of the type-erased `co_await` model behind Boost.Capy and Boost.Corosio. Dropping the standardization bid lets the libraries seek field adoption alongside C++26 `std::execution` despite undefined frame-prefix shims, thread-local allocator state, and receiver gaps.",
    "takeaways": [
      "**Intrusive queue and lifetimes:** Isolating a three-pointer FIFO queue in pure C++17 lets callback stacks like Boost.Asio share the scheduler alongside `<coroutine>` callers, while root-owned chains unwind abandoned frames innermost-first.",
      "**Portability and ABI hazards:** Synthesizing coroutine handles from ordinary objects violates ISO/IEC 14882 and breaks under ARM64e pointer authentication and hardware Control Flow Integrity until compiler support like P4126R2 ships, while thread-local `<memory_resource>` state complicates freestanding builds and shared libraries.",
      "**Sender bridges and governance:** Dual-protocol operations still hit fallback heap allocations, stop-source relays, and C++26 task compile failures with standard `std::execution` receivers, validating the shift to an informational record while narrow C++29 building blocks like P4223R2 and P4506R0 advance independently."
    ],
    "artworkCaption": "By pulling its straw poll, P4003R4 steps aside from a premature standards clash with `std::execution` so Boost.Capy's type-erased `co_await` model can earn independent field adoption first.",
    "artwork": "assets/artwork/p4003r4-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway switching yard where a ledger labeled RECORD and neutral lever overlook a narrow track switch braced by a shim beside a TRIAL sign."
  },
  {
    "paperId": "P4007R4",
    "mailing": "2026-12",
    "paperTitle": "Open Issues in std::execution::task",
    "authors": [
      "Vinnie Falco",
      "Mungo Gill"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "mungo-gill"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4007R4/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4007r4.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Shipping a Coroutine Task That Cannot Run on the Parallel Scheduler",
    "wireHeadline": "P4007R4 Urges Deferring C++26 Coroutine Task Over ABI and Scheduler Defects",
    "summary": "After WG21's Búzios patches for the second C++26 enquiry ballot, Vinnie Falco and Mungo Gill's P4007R4 endorses core senders while auditing the three `std::execution::task` subclauses. Because the default task rejects the parallel scheduler and freezes binary debt in `const` mangling and interim `co_yield` hooks, National Bodies must weigh C++29 deferral via technical comments or ballot disapproval.",
    "takeaways": [
      "**Scheduler and allocation traps:** Default `std::execution::task` rejects the standard parallel scheduler over exception completions, while P4453R1's patch for IE-133 still hits global allocation in synchronous waits and terminates on out-of-memory inside `noexcept` start paths.",
      "**Uncompiled text and ABI:** Both standalone prototypes diverge from the draft wording, where a mutable schedule method breaks `const` task schedulers and freezes mangled symbols alongside interim `co_yield` hooks that P4282R3 replaces with `co_return` for C++29.",
      "**Clean cut, rigid ballot:** Core senders (P2300R10), the parallel scheduler (P2079R10), and counting scopes (P3149R11) stand independent of `std::execution::task`, yet unconditional ISO voting rules force National Bodies to weigh technical comments against failing a C++26 ballot already tied to Contracts and ISO's three-year clock."
    ],
    "artworkCaption": "C++26's default `std::execution::task` rejects its own parallel scheduler at compile time, pressing National Bodies during an eight-week ISO ballot to separate unfinished coroutine wording from a ready sender foundation.",
    "artwork": "assets/artwork/p4007r4-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway engineer pulling an unfinished suspended carriage clear of parallel tracks as an official stands beside a single ballot lever."
  },
  {
    "paperId": "P4014R3",
    "mailing": "2026-12",
    "paperTitle": "The Sender Sub-Language For Beginners",
    "authors": [
      "Vinnie Falco",
      "Mungo Gill"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "mungo-gill"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4014R3/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4014r3.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "The Most Accurate Satire in the Post-Búzios Mailing",
    "wireHeadline": "P4014R3 Audits All 31 C++26 Sender Algorithms Behind Deadpan Beginner Guide",
    "summary": "Vinnie Falco and Mungo Gill's P4014R3 updates their deadpan beginner guide to all thirty-one post-Búzios C++26 sender algorithms, verifying examples against NVIDIA's stdexec while GCC, Clang, and Microsoft `<execution>` implementations remain incomplete. Past its skewed plain-C++ comparisons and Boost.Corosio pitch, the revision catalogs real `std::execution::task`, allocation, type-erasure, and stack-growth seams spilling into C++29.",
    "takeaways": [
      "**Deferred C++29 Repair Ledger:** Verifying all thirty-one post-Búzios sender algorithms still requires NVIDIA's stdexec, while `<execution>` header bloat in P4470R1, separate-compilation type erasure in P4223R2, `std::execution::task` allocator splits, and `co_await` stack growth push critical repairs into C++29.",
      "**Asymmetric Baseline Comparisons:** Although a custom retry sender adaptor genuinely balloons past a hundred lines beside a fifteen-line coroutine loop, P4014R3's plain-C++ counterparts rely on synchronous stack calls or `std::async` OS threads that forfeit structured lifetimes and zero-allocation execution graphs.",
      "**Corosio Bridge ABI Bet:** The closing pitch for Boost.Corosio's zero-allocation bridge in P4240R0 rests on synthesizing coroutine handles from the two-pointer frame prefix shared today by Clang, GCC, and MSVC, a de facto layout convention that P4126R2 still seeks to standardize."
    ],
    "artworkCaption": "Beneath its deadpan praise, P4014R3 exposes both the C++29 repair list trailing C++26 `<execution>` and the unstandardized coroutine-frame ABI bet underneath its own Boost.Corosio pitch.",
    "artwork": "assets/artwork/p4014r3-artwork.jpg",
    "artworkAlt": "Graphite illustration of a clocktower workshop where a primer, ledger, and unequal balance scale sit beside a tagged clockwork frame and a bridge resting on loose rollers."
  },
  {
    "paperId": "P4025R3",
    "mailing": "2026-12",
    "paperTitle": "The SG19 Priority List for C++29/32",
    "authors": [
      "Michael Wong",
      "Phil Ratzloff"
    ],
    "authorSlugs": [
      "michael-wong",
      "phil-ratzloff"
    ],
    "groups": [
      "SG19"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "numerics-and-performance",
    "categoryLabel": "Numerics & Performance",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4025R3/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4025r3.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "What SG19 Cut Matters More Than What It Kept",
    "wireHeadline": "SG19 Trims C++29 Machine Learning Roadmap in P4025R3 as Key Libraries Lag Kona Cutoff",
    "summary": "In P4025R3, Michael Wong and Phil Ratzloff pare back SG19's P4025R2 wish list into a C++29 roadmap focused on vocabulary types, baseline algorithms, and zero-copy contracts, leaving frameworks and parsers to the ecosystem. With only three full meetings before the Kona 2028 cutoff, `mdarray`, graphs, statistics, and tabular interchange still face stalled drafts, unproved concepts, and floating-point gaps.",
    "takeaways": [
      "**C++29 pipeline gaps:** Ahead of the Kona 2028 freeze, `mdarray` sits untouched since P3308R0 in May 2024, the P3126R4 graph suite awaits external users and freestanding traversal support, and P1708R10 statistics still owe answers to P3495R0 on NaNs, overflow, and constant evaluation.",
      "**Columnar interchange tension:** Dropping a standard data frame for a columnar contract is R3's sharpest cut, yet wrapping Apache Arrow and DLPack on ISO's three-year cycle risks trailing external C ABIs while overlooking P4034R0's warning about C++ package-management friction.",
      "**Hardware and toolchain realism:** Deferring narrow floats to IEEE P3109 and modeling block-scaled formats as `std::mdspan` layouts and accessors reflects sound hardware judgment, while Clang-centered Clad and Enzyme differentiation hooks still have to prove portability across GCC, MSVC, and EDG."
    ],
    "artworkCaption": "P4025R3 trades framework hype for small vocabulary types around `std::mdspan` and `std::linalg`, testing which numerics and graph proposals can actually reach standard-library rigor before the Kona 2028 freeze.",
    "artwork": "assets/artwork/p4025r3-artwork.jpg",
    "artworkAlt": "Graphite illustration of a stone drydock where shipwrights offload ornate superstructures, leaving a lean hull on unfinished keel blocks beside a harbor gangway and CUTOFF gate."
  },
  {
    "paperId": "P4034R0",
    "mailing": "2026-12",
    "paperTitle": "The Tower of Abstraction: What Lets Libraries Build on One Another",
    "authors": [
      "Vinnie Falco",
      "Mungo Gill",
      "Ville Voutilainen",
      "Nina Dinka Ranns",
      "Harry Bott"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "mungo-gill",
      "ville-voutilainen",
      "nina-dinka-ranns",
      "harry-bott"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4034R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4034r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Why a Shared Coroutine Task Will Not Give C++ a Cargo",
    "wireHeadline": "P4034R0 Authors Step Back From ISO C++ Networking While Understating Build Friction",
    "summary": "In the December 2026 WG21 mailing, Vinnie Falco and four coauthors survey fifteen languages in P4034R0, stepping back from standardizing ISO C++ networking while tying library growth to shared async contracts, available networking, and package tooling. The essay quietly frames P4003R4 and P4045R0 against C++26's `std::execution::task`, even as multi-compiler build and ABI fragmentation remain C++'s primary ecosystem bottleneck.",
    "takeaways": [
      "**Packaging Blocks Composition:** With 56.5% of surveyed C++ developers still compiling third-party source directly and Zig reaching over three thousand indexed projects after removing async syntax, C++'s primary bottleneck remains building and linking libraries across multiple compilers, standard libraries, C++20 module flags, and binary ABI boundaries.",
      "**Header Coroutine Contract:** Separately compiled C++ headers require a named, stable return type instead of deduced `auto` to compose `co_await` across translation units, a genuine library seam that P4034R0 uses to frame P4003R4 and P4045R0 against C++26's two-parameter `std::execution::task`.",
      "**Networking Scope Reset:** Having a longtime Networking TS champion and senior WG21 figures step back from standardizing sockets, HTTP, and TLS is healthy realism after a decade spanning ISO/IEC TS 19216:2018, P2453R0, and N5007, because network protocols evolve faster than ISO's three-year release cadence."
    ],
    "artworkCaption": "Stepping back from ISO C++ networking narrows WG21's async debate to P4003R4 and `std::execution::task`, while fragmented compilers, build tools, and binary ABIs still hold down C++'s tower of abstraction.",
    "artwork": "assets/artwork/p4034r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a mason setting aside networking blueprints beside a precision async collar while workers hand-fit mismatched stone blocks beneath a faint unbuilt tower."
  },
  {
    "paperId": "P4045R0",
    "mailing": "2026-12",
    "paperTitle": "Fourteen Languages, One Task Shape: Evaluating C++26 std::execution::task",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4045R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4045r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Real Coroutine Timing Trap Wrapped in a World Tour",
    "wireHeadline": "P4045R0 Audits C++26 Coroutine Task Frame Allocation During Second DIS Ballot",
    "summary": "Arriving in the post-Búzios December 2026 mailing during the second C++26 enquiry ballot, Vinnie Falco's P4045R0 pairs a fifteen-language socket survey with multi-compiler benchmarks to audit `std::execution::task`. Because C++20 coroutine frames allocate before a sender connects a receiver environment, National Bodies risk freezing an unshipped, ABI-splitting task into ISO/IEC 14882 ahead of C++29 redesigns.",
    "takeaways": [
      "**Allocation timing vise:** C++20 invokes coroutine promise allocation at call time before any receiver environment connects, forcing multi-layer `std::execution::task` code across translation units either onto global heap allocation or into `std::allocator_arg_t` signatures and custom environment types that split binary interfaces.",
      "**Pooled allocator guard discipline:** Propagating a recycling pool through a `thread_local` slot runs four-deep Linux coroutine chains roughly 1.26 times faster than default allocation in GCC, Clang, and MSVC builds, while requiring every raw resumption across mixed libraries to save and restore the slot before scoped arenas expire.",
      "**Clean C++26 deferral boundary:** Core `std::execution` from P2300R10, the P2079R10 parallel scheduler, and P3149R11 counting scopes form a self-contained C++26 baseline, letting WG21 defer `std::execution::task` until major standard libraries ship it and C++29 resolves symmetric transfer in P2583R4 and error syntax in P4282R3."
    ],
    "artworkCaption": "Across separately compiled protocol layers, C++20 allocates each coroutine frame at call time, long before a `std::execution::task` pipeline connects the receiver supplying its environment and allocator.",
    "artwork": "assets/artwork/p4045r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway switching yard separating a loaded freight car from an uncoupled supply tender across mismatched tracks beside held signal levers."
  },
  {
    "paperId": "P4089R2",
    "mailing": "2026-12",
    "paperTitle": "On the Diversity of Task Types: Why One `task` is Not Enough",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4089R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4089r2.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "One Coroutine Task Template Is Already Splitting at the Seams",
    "wireHeadline": "P4089R2 Challenges Single C++26 Coroutine Task Model Ahead of Second Ballot",
    "summary": "In P4089R2, Vinnie Falco argues that one environment-parameterized `std::execution::task` template fragments library boundaries and proposes a narrow `co_await` protocol for C++29 instead. Arriving after Búzios adopted P4453R1 for IE-133 allocation concerns, the essay backs the P4007R4 case to defer `std::execution::task` on the second C++26 ballot before an unshipped ABI freezes.",
    "takeaways": [
      "**Environment parameter fragmentation:** Customizing the open environment parameter on `std::execution::task` produces incompatible return types across libraries, silently strips upstream queries across default boundaries, and leaves allocation split across three separate channels even after P4453R1.",
      "**Narrow protocol systems costs:** Boost.Capy's fixed `co_await` context pointer lets specialized `promise_type` designs interoperate at compile time, yet its polymorphic memory resource, type-erased executor, thread-local storage, and move-constructible constraint burden freestanding, deterministic, and prvalue-only workloads.",
      "**Second C++26 ballot stakes:** With C++26 execution code confined to experimental repositories outside shipping GCC, Clang, and MSVC standard libraries in December 2026, the second draft ballot lets National Bodies weigh a three-year deferral to C++29 against decades of locked `std::execution::task` ABI."
    ],
    "artworkCaption": "Instead of forcing diverse coroutine domains through one environment-parameterized `std::execution::task` template, P4089R2 pitches a narrow `co_await` concept waist whose hosted context trade-offs now frame WG21's C++29 debate.",
    "artwork": "assets/artwork/p4089r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of a cracked iron TASK mold beneath a poised crucible, a pipe joint shedding routing tags, and three specialized vessels linked by an AWAIT coupling."
  },
  {
    "paperId": "P4126R2",
    "mailing": "2026-12",
    "paperTitle": "Consuming Awaitables Without a Coroutine Frame",
    "authors": [
      "Vinnie Falco",
      "Klemens Morgenstern",
      "Ville Voutilainen",
      "Krystian Stasiowski"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "klemens-morgenstern",
      "ville-voutilainen",
      "krystian-stasiowski"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4126R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4126r2.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Synthesizing Coroutine Handles Without Breaking Compiler ABIs",
    "wireHeadline": "P4126R2 Sketches Allocation-Free Coroutine Handles Behind an Opaque Base Class",
    "summary": "In P4126R2, Vinnie Falco, Klemens Morgenstern, Ville Voutilainen, and Krystian Stasiowski sketch `std::frame_cb` in `<coroutine>` so `std::execution` senders and callback objects can mint a `std::coroutine_handle<>` in place. This informational revision drops fixed two-pointer structs after compiler ABI mismatches surfaced, leaving MSVC, ARM64e, and pre-frame sizing to settle before freezing a C++29 layout.",
    "takeaways": [
      "**Abandoning Two-Pointer Structs:** Testing against real backends showed that user-supplied two-pointer prefixes break across LLVM calling-convention shifts, ARM64e pointer signing, and cross-library pre-frame metadata, pushing P4126R2 toward an implementation-owned `std::frame_cb` base class.",
      "**Preserving Downstream ABIs:** Separating `std::frame_cb` from the P4003R4 queue node confines `<coroutine>` to launch roots for C++17 codebases, while an opt-in trait lets `std::execution` pipelines adopt inline awaitable state and keep existing C++26 connection types.",
      "**Pending Toolchain Validation:** While Boost.Capy and standard-library prototypes on GCC and Clang already work, freezing `std::frame_cb` still requires MSVC standard-library and ARM64e sign-off on pre-frame storage size, `constexpr` construction, and portable tail-call transfer."
    ],
    "artworkCaption": "P4126R2 moves synthetic coroutine handles behind an opaque `std::frame_cb` boundary, trading fragile two-pointer layout hacks for a single chance to size `<coroutine>` base storage across every compiler ABI.",
    "artwork": "assets/artwork/p4126r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of a civil engineer measuring a recessed pier socket beneath a suspended granite block labeled OPAQUE BASE beside discarded twin timber struts."
  },
  {
    "paperId": "P4130R1",
    "mailing": "2026-12",
    "paperTitle": "Aligning SD-4 With ISO/IEC Directives",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4130R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4130r1.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "SD-4 Needs an Audit, and So Does P4130R1's Rewrite",
    "wireHeadline": "P4130R1 Proposes SD-4 Overhaul to Separate ISO Directives From WG21 Habits",
    "summary": "Revised after October's C++26 Draft International Standard disapproval, Vinnie Falco's P4130R1 offers modular replacement text across five parts of SD-4 to separate binding 2026 ISO/IEC Directives from local WG21 habits. While its authority tags, ballot-comment corrections, and appeal rules fix misleading folklore, its plenary poll rules, chair elections, and blogging carve-out introduce new governance snags.",
    "takeaways": [
      "**Authority and ballot rights:** P4130R1 tags every SD-4 rule by its source of power and replaces misleading ballot warnings with the 2026 ISO/IEC Directives, affirming National Body negative votes, mandatory comment responses, and the eight-week JTC 1 appeal path.",
      "**Plenary governance snags:** The candidate text undercuts its own Saturday poll mandate by exempting items already approved by an explicit poll, while moving subgroup-chair confirmation to plenary Expert headcounts favors large employer delegations over SC 22's one-country-one-vote balance.",
      "**ISO media rule conflict:** Permitting delegates to publish unattributed summaries of closed-session pros and cons in blog posts pushes directly against the 2026 Directives rule restricting public commentary on meeting discussions to leadership in official press contexts."
    ],
    "artworkCaption": "P4130R1 holds WG21's SD-4 orientation sheet against the 2026 ISO/IEC Directives, separating sovereign ballot rights from workshop habits while testing where prose rules meet room politics.",
    "artwork": "assets/artwork/p4130r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of an inspection desk where wax seals are pried from a manual beside a bound charter and jammed gears, overlooking an assembly chamber."
  },
  {
    "paperId": "P4150R1",
    "mailing": "2026-12",
    "paperTitle": "Multidimensional Index-based For Each",
    "authors": [
      "Nicolas Morales",
      "Mark Hoemmen",
      "Damien Lebrun-Grandie"
    ],
    "authorSlugs": [
      "nicolas-morales",
      "mark-hoemmen",
      "damien-lebrun-grandie"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4150R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4150r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Good Design Behind Sloppy Wording in P4150R1",
    "wireHeadline": "P4150R1 Brings Layout-Aware mdspan Index Loops to LEWG Amid Header and Wording Snags",
    "summary": "In P4150R1, Nicolas Morales, Mark Hoemmen, and Damien Lebrun-Grandie propose sequential and parallel `for_each_index` overloads that walk an `mdspan` layout mapping's index space. Arriving at LEWG after SG9 and SG1 reviews, the revision pairs sound API fundamentals with a risky callable return reversal, an `<mdalgorithm>` split from `<mdspan>`, and wording bugs requiring a clean R2.",
    "takeaways": [
      "**Unordered return hazard:** Because `for_each_index` walks a layout mapping in an implementation-chosen order for cache or GPU locality, reversing P4150R0 to return a stateful callable like `std::for_each` invites subtle bugs in non-associative floating-point accumulation.",
      "**Fragmented header boundary:** Proposing `<mdalgorithm>` splits multidimensional algorithms across two headers six months after P3242R4 placed copy and fill into `<mdspan>` for C++29, leaving freestanding rules unsettled for embedded `<mdspan>` users.",
      "**Mechanical wording regressions:** The specification queries rank on the mapping rather than its extents type, names an undeclared template parameter, puts runtime layout invariants into compile-time constraints, and pastes a return clause onto the void-returning parallel overload."
    ],
    "artworkCaption": "A disciplined layout-aware `for_each_index` design for `mdspan` meets committee friction in P4150R1, where unordered functor returns, an `<mdalgorithm>` header split, and raw wording bugs demand a cleaner R2.",
    "artwork": "assets/artwork/p4150r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of an architect holding down a torn, flawed two-part blueprint before a three-dimensional coordinate lattice while an assistant offers a misaligned tally counter."
  },
  {
    "paperId": "P4168R2",
    "mailing": "2026-12",
    "paperTitle": "Fix defects in floating-point std::from_chars (LWG3081, LWG3082, LWG3456)",
    "authors": [
      "Jan Schultke"
    ],
    "authorSlugs": [
      "jan-schultke"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "numerics-and-performance",
    "categoryLabel": "Numerics & Performance",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4168R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4168r2.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A welcome fix for floating-point from_chars that breaks subnormals on the way out",
    "wireHeadline": "LEWG forwards P4168R2 floating-point from_chars fix despite subnormal error reversal",
    "summary": "Jan Schultke's P4168R2 updates floating-point `std::from_chars` in `<charconv>` to write signed zero on underflow and signed infinity on overflow, advancing 23 to 0 from LEWG in Búzios as a retroactive C++17 fix. Yet a same-day R2 reversal mandates `result_out_of_range` on subnormals, breaking `std::to_chars` round-trips across all three standard libraries while a flawed grammar rewrite rejects valid inputs.",
    "takeaways": [
      "**Overflow behavior standardized:** Writing signed zero on underflow and signed infinity on overflow resolves LWG 3081 and CWG 2723 while matching deployed behavior in MSVC STL, libc++, and Boost.CharConv.",
      "**Subnormal round-trip breakage:** Requiring `result_out_of_range` on subnormal underflow contradicts libstdc++, libc++, and MSVC STL and makes `std::from_chars` reject shortest-representation subnormal strings like \"1e-45\" produced by `std::to_chars`.",
      "**Standalone grammar defects:** Replacing C23 references with custom wording leaves LWG to fix rules that reject leading-dot strings like \".5\", break plain integers like \"42\" under literal syntax, and mishandle NaN edge cases."
    ],
    "artworkCaption": "Forwarded 23 to 0 by LEWG in Búzios, P4168R2 aligns overflow handling in `std::from_chars` even as a same-day subnormal reversal breaks `std::to_chars` round-trips across all three major standard libraries.",
    "artwork": "assets/artwork/p4168r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of a civic assay hall where three aligned balance scales stand above a sealed R2 decree and a shut return gate blocking a tiny weight."
  },
  {
    "paperId": "P4172R2",
    "mailing": "2026-12",
    "paperTitle": "ContextAwaitable for Coroutine-Native Byte-Oriented I/O",
    "authors": [
      "Vinnie Falco",
      "Steve Gerbino",
      "Mungo Gill"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "steve-gerbino",
      "mungo-gill"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4172R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4172r2.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Coroutine I/O Rationale Finally Willing to Show Its Seams",
    "wireHeadline": "P4172R2 Drops Standardization Push to Document ContextAwaitable I/O Trade-Offs",
    "summary": "In December 2026, Vinnie Falco, Steve Gerbino, and Mungo Gill dropped their immediate standardization push for P4172R2, reframing this P4003R4 rationale on ContextAwaitable byte I/O as an informational LEWG record. Keeping Boost.Capy and Boost.Corosio in library space protects C++ ABI while deployments test their clean task boundary against compiler-hardening limits, ambient `<memory_resource>` state, and `std::execution` friction.",
    "takeaways": [
      "**Synthetic Handle Fragility:** Mimicking an undocumented two-pointer frame prefix to build a zero-allocation `std::coroutine_handle` requires compiler barriers on Clang and breaks outright under ARM64e pointer authentication and hardware Control Flow Integrity until vendors standardize a compiler-managed base like P4126R2.",
      "**Ambient Allocator Hazards:** Routing frame recycling through per-thread `<memory_resource>` state requires thread-local storage and cross-DLL plumbing studied in P4506R0, risks dangling arena pointers on raw resumptions, and runs 1.26 to 1.34 times faster than default allocation and mimalloc on Linux Clang call chains.",
      "**Ecosystem Integration Gaps:** Boost.Capy's dual-protocol awaitable currently fails to compile inside a default C++26 `std::execution` task, while P4223R2 propagates recycling pools through connected senders cleanly and independent ContextAwaitable adoption beyond the authors' own libraries rests on a single migration report in P4125R1."
    ],
    "artworkCaption": "Stepping back from an immediate WG21 vote lets P4172R2 expose the compiler-hardening seams and ambient-allocator compromises hidden beneath Boost.Capy's clean `co_await` surface.",
    "artwork": "assets/artwork/p4172r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of a naval architect stepping back from an open ship hull hatch exposing makeshift interior seams beside an unbolted STANDARD plaque and harbor field trial."
  },
  {
    "paperId": "P4176R2",
    "mailing": "2026-12",
    "paperTitle": "Grammar non-terminals for postfix-expressions",
    "authors": [
      "Vlad Serebrennikov"
    ],
    "authorSlugs": [
      "vlad-serebrennikov"
    ],
    "groups": [
      "CWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4176R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4176r2.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Teaching the C++ Grammar to Name Its Own Postfix Expressions",
    "wireHeadline": "WG21 Adopts P4176R2 to Split C++29 Postfix Grammar into Eleven Named Productions",
    "summary": "Adopted for C++29 in Búzios, Vlad Serebrennikov's P4176R2 splits ISO/IEC 14882's monolithic postfix expression rule into eleven named grammar productions and replaces loose prose descriptions across the core and library wording. This specification refactor preserves identical compiler behavior and ABI compatibility while tightening wording around parenthesized pseudo-destructor calls and clearing the path for fixes like CWG 3180.",
    "takeaways": [
      "**Búzios Wording Refinements:** Replacing informal English phrases with exact grammar productions prompted CWG to explicitly permit parenthesized member accesses in scalar pseudo-destructor calls, refine function-call rules to denote overload sets, and update deprecated `volatile` wording missed in P4176R1.",
      "**Restraint in Template Rules:** Serebrennikov kept the expanded cast and functional-conversion grammar lists inside the template dependence rules while collapsing only `typeid`, ensuring readers can still see which embedded type name, operand, or argument list makes an expression dependent.",
      "**Identical Toolchain Behavior:** GCC, Clang, MSVC, and EDG keep their existing implementations, ABI surfaces, and C compatibility intact because P4176R2 leaves the C++ token language bit-for-bit identical while cleaning up specification drift in `const_cast`, `this` member access, and postfix decrement."
    ],
    "artworkCaption": "Eleven named grammar productions bring ISO/IEC 14882's postfix expression wording into alignment with how C++ compilers already model syntax, clearing decades of specification drift while leaving every compiled binary unchanged.",
    "artwork": "assets/artwork/p4176r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of an archivist dividing a worn POSTFIX ledger into an indexed cabinet of slim folios while a printing press runs steadily behind glass arches."
  },
  {
    "paperId": "P4183R0",
    "mailing": "2026-12",
    "paperTitle": "Mirror-Committee Unanimity and Sovereign Ballot Signal in ISO C++",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4183R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4183r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Nine No Votes, Eleven Abstentions, and the Mirror-Committee Veto",
    "wireHeadline": "P4183R0 Shows Nine Negative Votes Defeated C++26 Ballot and Scrutinizes Mirror Unanimity",
    "summary": "In the post-Búzios mailing, Vinnie Falco's P4183R0 answers P4454R0 by showing that nine negative votes defeated the October 2026 C++26 enquiry ballot even if all 11 uncounted SC 22 participating members had voted Yes. Ahead of the second enquiry ballot, it warns that informal mirror-panel unanimity lets one holdout reduce specialist majorities to advisory Abstain votes.",
    "takeaways": [
      "**October Ballot Arithmetic:** Even if all 11 uncounted SC 22 participating members had voted Yes in October 2026, the 9 explicit No votes out of 33 counted ballots would still land at 27.3% and breach ISO's 25.0% negative ceiling.",
      "**Unanimity Veto Mechanics:** On an eight-to-twelve-seat domestic mirror panel, an informal unanimity habit lets a single holdout flatten an 11-to-1 specialist split into an Abstain that hides the real vote margin from the national standards agency and downgrades technical comments to advisory status.",
      "**Asymmetric Ballot Leverage:** Because ISO's one-quarter negative ceiling requires three Yes votes for every No vote, blocking a country's Disapprove into an Abstain removes triple the leverage of blocking an Approve, even as formal rules at bodies like BSI, DIN, AFNOR, and JISC limit how widely informal unanimity still applies."
    ],
    "artworkCaption": "Nine negative votes defeated the October 2026 C++26 ballot outright, while P4183R0 traces how one mirror-committee holdout can turn an 11-to-1 specialist majority into an Abstain.",
    "artwork": "assets/artwork/p4183r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a mechanical voting box with one jammed lever dropping an ABSTAIN shutter beside a balance scale weighed down by nine dark cubes."
  },
  {
    "paperId": "P4184R0",
    "mailing": "2026-12",
    "paperTitle": "In Defense of ISO: Contracts, Common Questions, and Sovereign Review",
    "authors": [
      "Vinnie Falco",
      "John Spicer",
      "Gabriel Dos Reis"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "john-spicer",
      "gabriel-dos-reis"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4184R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4184r0.pdf",
    "publishedAt": "2026-12-18",
    "model": "gemini-4-neon-1m-high",
    "headline": "Whole Programs, Composed Libraries, and the Cost of Leaving ISO",
    "wireHeadline": "P4184R0 Defends ISO Review and Challenges C++26 Contracts ABI Before Second Ballot",
    "summary": "After National Bodies disapproved the first C++26 draft and Búzios plenary rejected removing Contracts 41 to 90 while merging P4451R2, Vinnie Falco, John Spicer, and Gabriel Dos Reis defend sovereign ISO review in P4184R0. They argue that P2900R14 link-time handlers and enforced `pre` checks break composed multi-library ABIs and jeopardize C++26 on the second enquiry ballot.",
    "takeaways": [
      "**Composed library binary seams:** Under P2900R14, mixed translation-unit modes emit competing weak definitions for `inline` functions and templates controlled by link order, while link-time replaceable throwing handlers block non-throwing code generation and clash with shipping `noexcept` hardening on `std::vector`.",
      "**P4451R2 enforced specifier traps:** Merging P4451R2 forces low-level headers to include `<contracts>` for ordinary name lookup on `pre`, evaluates passing predicates twice under experimental caller-side checking, and introduces silent undefined behavior when downstream binaries relink against widened shared-library preconditions.",
      "**ISO exit governance costs:** Leaving ISO as explored in P4454R0 would forfeit World Trade Organization technical-trade standing, NATO procurement bindings to ISO/IEC 14882, and draft republication rights, while moving into ANSI/INCITS would replace individual headcount voting with one vote per paying organization."
    ],
    "artworkCaption": "Across the divide between uniform whole-program builds and precompiled library archives, P4184R0 urges deferring unsettled Contracts ABIs rather than risking C++26 ratification or ISO/IEC 14882 treaty standing.",
    "artwork": "assets/artwork/p4184r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a civic surveyor pulling a hold brake next to a charter stone as wet concrete pours toward a misaligned stone bridge arch."
  },
  {
    "paperId": "P4185R3",
    "mailing": "2026-12",
    "paperTitle": "Absolute Quantities",
    "authors": [
      "Mateusz Pusz"
    ],
    "authorSlugs": [
      "mateusz-pusz"
    ],
    "groups": [
      "SG6"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "numerics-and-performance",
    "categoryLabel": "Numerics & Performance",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4185R3/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4185r3.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Third Kind of Quantity Needs Its Own Prototype First",
    "wireHeadline": "P4185R3 Asks SG6 to Flip Default C++ Quantity Type Ahead of Full Prototype",
    "summary": "Returning to SG6 after Brno, Mateusz Pusz's P4185R3 flips `quantity` to an absolute amount and moves signed differences to `delta` so kelvin temperatures multiply cleanly. Although his mp-units prototype caught five library errors and three example bugs, steep arithmetic friction means SG6 needs a working Option B vector prototype and published P3045R11 and P4487R0 baselines before polling.",
    "takeaways": [
      "**Routine arithmetic friction:** Splitting absolutes from differences breaks compound subtract-assignment on masses, turns speed times `std::chrono::duration` into a difference, separates `hypot` from `sqrt` return types, and forced four explicit conversions across mp-units's own examples.",
      "**Prototype and dependency gaps:** The GCC 15 and Clang 21 prototype runs Option A with roughly 120 `delta` vector edits, while Poll 2 asks SG6 to back an Option B alias rule still awaiting prototype code, P3045R11 and P4487R0 publication, and reconciliation with P4411R1's unary-minus return type.",
      "**Validation before LEWG handoff:** With P3045R10 already before LEWG, locking in a breaking `quantity` default requires MSVC and EDG builds plus realistic compile-time benchmarks beyond two small static test files."
    ],
    "artworkCaption": "Separating ratio-scale amounts from signed `delta` intervals lets kelvin temperatures multiply cleanly in P4185R3, yet forces everyday C++ physics formulas across a steeper three-type boundary.",
    "artwork": "assets/artwork/p4185r3-artwork.jpg",
    "artworkAlt": "Graphite illustration of a three-pan balance labeled POINT, DELTA, and ABSOLUTE beside everyday weights, a stepped divider, an unfinished mechanical prototype, and a sealed charter."
  },
  {
    "paperId": "P4198R1",
    "mailing": "2026-12",
    "paperTitle": "Runtime Indexed Tuples",
    "authors": [
      "Abdul Muneem"
    ],
    "authorSlugs": [
      "abdul-muneem"
    ],
    "groups": [
      "LEWGI"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4198R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4198r1.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "When a Runtime Tuple Proposal Turns Into an Interpreter Engine",
    "wireHeadline": "P4198R1 Brings a Flawed Tuple-Backed Scripting Runtime Pitch to LEWGI Review",
    "summary": "Abdul Muneem's P4198R1 cuts the reference-holding `std::variant` and optional parts of P4198R0, reframing runtime-indexed tuples for LEWGI as the storage engine of an interpreted scripting language. Because a static `constexpr` table already indexes `std::tuple` in constant time while preserving ABI, bundling broken C++26 reference code with an interpreter framework obscures a modest library utility.",
    "takeaways": [
      "**Static table dispatch:** A read-only `constexpr` offset or function-pointer table dispatches `std::tuple` runtime indexing in constant time while preserving ABI, whereas P4198R1 pays per-element `std::variant` pointer overhead, individual heap allocations, and logarithmic `std::flat_map` lookups.",
      "**Broken reference implementation:** Even the class definition misconfigures `std::flat_map` with fixed-size arrays and an integer comparator for string keys, while uninstantiated C++26 member templates dangle internal pointers on copy or move, leak heap storage, invert bounds checks, and invoke unspliced reflections.",
      "**Library scope boundary:** Zero-overhead runtime visitation over `std::tuple` is a testable C++26 library question, whereas bundling stream-driven object construction and string-to-index tables pulls P4198R1 into application-framework design that requires stripping out the interpreter layer and benchmarking real toolchains."
    ],
    "artworkCaption": "P4198R1 trades a compact `constexpr` jump table over `std::tuple` for an inline `std::variant` pointer array and a bespoke scripting-engine architecture that obscures a modest runtime-visitation primitive.",
    "artwork": "assets/artwork/p4198r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a watchmaker unbolting a sprawling, tangled mechanical engine beside a compact slotted index dial on a wooden workbench."
  },
  {
    "paperId": "P4199R1",
    "mailing": "2026-12",
    "paperTitle": "National Body Reviewer's Guide to C++26 Ballot and ISO Governance",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4199R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4199r1.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Reviewer's Guide That Only Reads One Author",
    "wireHeadline": "P4199R1 Packages 23 Falco-Authored Papers as a C++26 National Body Ballot Guide",
    "summary": "Expanding August's ten-paper P4199R0 index, P4199R1 groups twenty-three post-Búzios papers authored or co-authored by Vinnie Falco as a National Body guide for the revised C++26 enquiry ballot. Alongside C++29 coroutine and allocator work, Tracks 1 and 2 point delegations to ISO voting rules and concrete ABI, linkage, and allocation audits of Contracts (P4451R2) and `std::execution::task` (P4453R1).",
    "takeaways": [
      "**Single Portfolio Scope:** Every one of the twenty-three summarized papers in the 154-document mailing was authored or co-authored by Vinnie Falco, who places his C++ Alliance disclosure at the end and bundles six C++29 coroutine-reactor papers into a C++26 ballot guide.",
      "**ABI and Allocation Audits:** Tracks 1 and 2 direct reviewers to companion audits in P4510R0 on `<contracts>` declaration lookup, caller-side elision, and violation-handler linkage after P4451R2, and in P4007R4 on pre-connection coroutine frame allocation, heap fallbacks, and scheduler limits in `std::execution::task` after P4453R1.",
      "**Sovereign ISO Ballot Rules:** Track 1's governance summaries (P4130R1, P4183R0, and P4518R0) accurately note that under the 2026 ISO/IEC Directives, SD-4 remains internal WG21 guidance, casting Abstain affirmatively fulfills a participating member's voting duty, and mirror-panel voting customs belong strictly to each country."
    ],
    "artworkCaption": "Billed as a C++26 National Body ballot compass, P4199R1 indexes 23 papers authored or co-authored by Vinnie Falco spanning Contracts and `std::execution::task` defect audits alongside C++29 coroutine plans.",
    "artwork": "assets/artwork/p4199r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a civic archive reviewer measuring structural blueprints beside a GUIDE lectern, one identical stack of volumes, a LATER tray, and a BALLOT box."
  },
  {
    "paperId": "P4200R0",
    "mailing": "2026-12",
    "paperTitle": "The Constitution of ISO C++: WG21 and the Sovereign National Body",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4200R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4200r0.pdf",
    "publishedAt": "2026-12-18",
    "model": "gemini-4-neon-1m-high",
    "headline": "Reading the ISO Charter Back to WG21, Picture Book Included",
    "wireHeadline": "P4200R0 Asserts SC 22 National Body Authority Over C++26 and Counters ISO Exit Talk",
    "summary": "In P4200R0, Vinnie Falco and Gabriel Dos Reis answer Herb Sutter's P4454R0 after National Bodies disapproved the C++26 enquiry draft over P2900R14 contracts and Búzios plenary voted 41 to 90 against removal. Their brief shows why SC 22 holds final ratifying power over ISO/IEC 14882, though overbroad legal claims and an attached watercolor storybook undercut its credibility.",
    "takeaways": [
      "**Sovereign ballot mechanics:** ISO copyright and defense procurements tied to ISO/IEC 14882 keep GCC, Clang, MSVC, and EDG aligned under SC 22, while ISO's thirty-six-month project clock pressures WG21 to sever a disputed `<contracts>` design rather than risk losing static reflection, `std::linalg`, and `std::execution`.",
      "**Subgroup consensus boundaries:** P4200R0 rightly flags where WG21's SD-4 contradicts the 2026 ISO/IEC Directives on National Body ballots and eight-week JTC 1 appeals, yet it overreaches by treating P2900R14's subgroup advancement as unlawful when ISO rules let leadership register sustained opposition and proceed.",
      "**Shipping proof required:** With the 12 to 8 participating-member ballot failure driven largely by off-list outreach to non-participating nations around Bjarne Stroustrup's opposition, avoiding repeat standoffs requires proving mixed-flag separate compilation and `noexcept` boundaries across independently built libraries before features enter a draft."
    ],
    "artworkCaption": "After Búzios plenary voted 41 to 90 to keep P2900R14 contracts despite National Body disapproval, P4200R0 pairs a sharp SC 22 governance brief with a pastel magistrate storybook.",
    "artwork": "assets/artwork/p4200r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a stationmaster gripping a brake lever beside an open charter book and storybook, overseeing four locomotives and workers uncoupling a railcar."
  },
  {
    "paperId": "P4221R4",
    "mailing": "2026-12",
    "paperTitle": "Atomic Compare",
    "authors": [
      "Maged Michael",
      "Paul McKenney",
      "Michael Wong"
    ],
    "authorSlugs": [
      "maged-michael",
      "paul-mckenney",
      "michael-wong"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4221R4/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4221r4.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Atomic Compare Fills a Real Gap Until It Wanders Into the C Header",
    "wireHeadline": "P4221R4 Brings Read-Only Atomic Compare to LEWG While Raising C Header Concerns",
    "summary": "P4221R4 by Maged Michael, Paul McKenney, and Michael Wong adds `compare_load` to `std::atomic`, atomic references, and atomic smart pointers, comparing value representations on read while ignoring padding and keeping matched cache lines shared. Heading from SG1 to LEWG after Brno revisions, the C++29 paper needs its premature `<stdatomic.h>` declarations removed and its examples tightened.",
    "takeaways": [
      "**Padding-safe read checks:** Unlike `memcmp` on uninitialized padding or `compare_exchange_strong` dirtying a shared cache line on every match, `compare_load` compares value representations on read and complements the C++29 pointer-zap rules in P2414R12 and P3347R6.",
      "**C compatibility hazard:** Putting non-member declarations into `<stdatomic.h>` breaks the precedent set by C++20 waiting and C++26 reduction functions, risking global-namespace collisions with WG14 while clashing with ISO C's stricter failure memory-ordering rules.",
      "**Toolchain and hardware reality:** On libstdc++ and MSVC STL, atomic shared pointers still acquire an internal spinlock even when `compare_load` saves two reference-count updates, while separate success and failure load orderings offer questionable gains on x86-64 and AArch64."
    ],
    "artworkCaption": "P4221R4 lets `std::atomic` verify expected values on a shared cache line instead of forcing a cache-dirtying write, provided LEWG keeps C++-only declarations out of `<stdatomic.h>`.",
    "artwork": "assets/artwork/p4221r4-artwork.jpg",
    "artworkAlt": "Graphite illustration of an archivist inspecting a glass-covered shared ledger with a slotted gauge while a clerk reaches across an iron fence toward a C header wing."
  },
  {
    "paperId": "P4223R2",
    "mailing": "2026-12",
    "paperTitle": "Towards senders in interfaces",
    "authors": [
      "Ian Petersen"
    ],
    "authorSlugs": [
      "ian-petersen"
    ],
    "groups": [
      "SG1",
      "SG14",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4223R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4223r2.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Erasing the Factory Instead of the Sender",
    "wireHeadline": "P4223R2 Proposes Single-Allocation Type-Erased Sender Functions for C++29 Interfaces",
    "summary": "In the post-Búzios mailing for SG1, SG14, and LEWG, Ian Petersen's P4223R2 syncs `std::execution::function` and `std::execution::get_frame_allocator` with NVIDIA's stdexec, erasing a stateless factory so virtual C++29 calls allocate once at `connect`. While resolving coroutine frame-lifetime ordering, the proposal faces scrutiny over inline-buffer ABI bloat, opt-in cancellation, pending GPU device builds, and C++26 domain seams.",
    "takeaways": [
      "**Single allocation at connect:** Erasing a stateless factory instead of a sender defers the lone operation-state allocation until `connect`, letting callers supply deterministic recycling or stack-like allocators via `std::execution::get_frame_allocator`.",
      "**ABI and cancellation traps:** Curried arguments expose parameter types in the wrapper's ABI, stdexec's fixed 64-byte inline buffer burns 6.4 MB across 100,000 oversized 295-byte operations, and opt-in query forwarding drops unlisted stop requests silently across interface boundaries.",
      "**C++26 execution domain seams:** Outer domains can intercept an opaque `std::execution::function` and break its `noexcept` and completion contracts, while runtime branching between inline cache hits and remote completions forces downstream parallel bulk work to degrade to serial execution."
    ],
    "artworkCaption": "By erasing a stateless factory rather than a sender, P4223R2 delays its lone frame allocation until `connect` while exposing sharp ABI and execution-domain trade-offs across virtual C++29 boundaries.",
    "artwork": "assets/artwork/p4223r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of a patternmaker passing a slender iron plate through a brick foundry wall to a foreman coupling a hoist beside stacked molding frames."
  },
  {
    "paperId": "P4240R0",
    "mailing": "2026-12",
    "paperTitle": "Socket Networking With Boost.Corosio and std::execution",
    "authors": [
      "Vinnie Falco",
      "Mungo Gill"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "mungo-gill"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4240R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4240r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Coroutine Sockets Can Feed `std::execution`, With Two ABI Strings Attached",
    "wireHeadline": "P4240R0 Bridges Boost.Corosio Sockets to std::execution While Exposing C++29 ABI Gaps",
    "summary": "In December 2026 paper P4240R0, Vinnie Falco and Mungo Gill bridge Boost.Corosio's coroutine socket reactor to `std::execution` via NVIDIA's stdexec across five C++23 demos on Clang, GCC, and MSVC. Keeping networking in ecosystem libraries, the R0 report narrows WG21's C++29 question to whether maintainers will standardize synthetic `std::coroutine_handle` bases and thread-local allocator slots.",
    "takeaways": [
      "**Stream read channel friction:** Because a TCP read can deliver valid partial bytes alongside an `std::error_code` on the same transfer, Boost.Corosio blocks naive `std::execution` channel splitting at compile time and preserves byte counts via an out-parameter pointer or a bundled value-channel result.",
      "**Windows loopback benchmark results:** Under `std::stop_token`, steady-state bridged reads match native coroutine tasks on Clang 22.1 and trail by roughly 3.5 percent on GCC 16.2 and nearly 9 percent on MSVC 14.51, while P4223R2 recycled type-erased senders still trail coroutines by 3 to 9 percent across source-file boundaries.",
      "**Hidden toolchain ABI dependencies:** Boost.Capy embeds a synthetic 16-byte `std::coroutine_handle` base inside sender operation state (P4126R2) and routes stack-arena allocators through a thread-local slot (P4506R0), making portable C++29 adoption contingent on compiler and runtime guarantees across ARM64e pointer signing, shared libraries, and fibers."
    ],
    "artworkCaption": "One coroutine-native socket reactor feeds both `co_await` tasks and `std::execution` sender pipelines in P4240R0, resting its zero-allocation bridge on synthetic coroutine handles and thread-local allocator slots.",
    "artwork": "assets/artwork/p4240r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a waterworks intake manifold bridging a single iron pipe and branching brass valves, supported on two provisional screw-jacks inspected by kneeling engineers."
  },
  {
    "paperId": "P4247R0",
    "mailing": "2026-12",
    "paperTitle": "std::uabs",
    "authors": [
      "Jan Schultke"
    ],
    "authorSlugs": [
      "jan-schultke"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "numerics-and-performance",
    "categoryLabel": "Numerics & Performance",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4247R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4247r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "std::uabs Should Not Inherit Every Quirk of std::abs",
    "wireHeadline": "P4247R0 Proposes std::uabs for C++29 Amid C2y Compatibility and Promotion Clashes",
    "summary": "Jan Schultke brings P4247R0 to LEWG in the December 2026 post-Búzios mailing, proposing `std::uabs` for C++29 to return a representable unsigned magnitude where `std::abs` overflows into undefined behavior. Straddling C2y compatibility and generic C++ saddles the R0 draft with legacy integer-promotion traps, inconsistent return widths, and `<cstdlib>` and `<cmath>` wording bugs.",
    "takeaways": [
      "**Conflicted C2y Compromise:** P4247R0 diverges from C2y on 64-bit signed inputs to serve generic C++ yet rejects unsigned integer overloads in the name of C equivalence, leaving generic templates incomplete while deferring C2y's wider named functions.",
      "**Integer Promotion Traps:** Starting concrete overloads at int widens 8-bit and 16-bit signed inputs into narrowing errors, breaks unsigned short portability on 16-bit freestanding targets, and splits return-width rules across standard, extended, and P3666R5 bit-precise integers.",
      "**R0 Wording Defects:** The proposed wording silently adds an unconstrained `std::abs` template that hijacks narrow, unsigned, and convertible user types, leaks long and long-long C functions into `<cmath>`, and couples `<cstdlib>` and `<cmath>` to `<type_traits>`."
    ],
    "artworkCaption": "Before patching R0 wording, LEWG must choose whether `std::uabs` waits for a C2y `<cstdlib>` rebase or becomes a constrained, width-preserving C++29 template that leaves 1989 `std::abs` promotion baggage behind.",
    "artwork": "assets/artwork/p4247r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway switching yard where a bolted 1989 iron sled jams against a stone abutment beside an open track marked EXACT WIDTH."
  },
  {
    "paperId": "P4282R3",
    "mailing": "2026-12",
    "paperTitle": "Away From co_yield For std::execution::task",
    "authors": [
      "Robert Leahy"
    ],
    "authorSlugs": [
      "robert-leahy"
    ],
    "groups": [
      "SG1",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4282R3/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4282r3.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "When co_return Quietly Cancels Your Task",
    "wireHeadline": "SG1 Forwards P4282R3 Task Return Proposal With Unpatched Silent Cancellation Bug",
    "summary": "Robert Leahy's P4282R3 adds `co_return` error and stopped overloads to `std::execution::task` for C++29, winning unanimous SG1 forwarding to LEWG in Búzios. Two days after its cover date, a stdexec bug report showed the proposed stopped overload silently cancels empty-brace returns, giving LEWG reason to hold the paper for R4 and operation-state repairs.",
    "takeaways": [
      "**Silent Overload Trap:** Returning empty braces from a non-void `std::execution::task` selects P4282R3's non-template stopped overload ahead of the templated value hook, silently cancelling default-constructed returns through a defect upstream stdexec patched on November 26.",
      "**Operation State Defects:** Replacing the exception pointer with a boolean flag and an optional `std::variant` shifts task layout and ABI from C++26, fails to compile with empty error lists, boxes error or stop tags inside `std::any` results, and drops exceptions thrown while unwinding a stopped return.",
      "**Contradictory Yield Expansion:** Despite arguing against `co_yield` for coroutine termination on top of C++29's P3950R1 core fix, P4282R3 retains the existing `co_yield` error path and quietly adds a `co_yield` stopped overload that doubles the yield surface area."
    ],
    "artworkCaption": "Two days after SG1 unanimously forwarded P4282R3 in Búzios, a stdexec bug report exposed how its non-template stopped overload turns ordinary empty-brace `co_return` statements into silent task cancellation.",
    "artwork": "assets/artwork/p4282r3-artwork.jpg",
    "artworkAlt": "Graphite illustration of an empty railway flatcar silently diverted at a junction from a VALUE main line onto a STOPPED siding while an inspector checks the blueprint."
  },
  {
    "paperId": "P4284R2",
    "mailing": "2026-12",
    "paperTitle": "Addenda to the Undefined Behavior and IFNDR Annexes",
    "authors": [
      "Joshua Berne"
    ],
    "authorSlugs": [
      "joshua-berne"
    ],
    "groups": [
      "CWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4284R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4284r2.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Keeping the New Undefined Behavior Annexes Honest",
    "wireHeadline": "WG21 Adopts P4284R2 Repair Pass for C++29 Undefined Behavior and IFNDR Annexes",
    "summary": "Adopted at Búzios after Core wording review, Joshua Berne's P4284R2 syncs C++29's core-language undefined behavior and IFNDR annexes from P3596R3 with concurrent Brno motions while fixing inverted rules, swapped snippets, and omitted entries. Because compiler teams and safety committees read these annexes as checklists, keeping them trustworthy demands ongoing CWG wording discipline rather than editorial housekeeping.",
    "takeaways": [
      "**Concurrent Brno updates:** Six June plenary papers, including P2434R5 pointer provenance via `reinterpret_cast`, P4101R1 immediate-object rules, P3899R3 floating-point overflow, and P3950R1 coroutines, required immediate revisions to the newly merged annexes.",
      "**Reviewer defect sweep:** Post-merge inspection caught an inverted ODR condition, swapped scalar and array `delete[]` entries, eight missing template rules, four missing contracts cases, and width-dependent examples now rewritten using `<cstdint>` and `<stdfloat>`.",
      "**Core wording governance:** Because these core-language annexes place cross-reference anchors inside normative text and faced same-meeting churn from P4488R0 and CWG 3232 at Búzios, keeping them reliable requires formal CWG wording review rather than editorial upkeep."
    ],
    "artworkCaption": "Adopted at Búzios just five months after P3596R3 landed at Brno, P4284R2 shows that C++29's undefined behavior annexes stay trustworthy only when CWG polices them alongside the moving core language.",
    "artwork": "assets/artwork/p4284r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of two inspectors in a civic map hall checking an inverted tag and bolting a steel rod between a CORE chart and an ANNEX ledger."
  },
  {
    "paperId": "P4286R0",
    "mailing": "2026-12",
    "paperTitle": "Scoping Continuation Executors to Hosted Coroutine Event Loops",
    "authors": [
      "Vinnie Falco",
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "ville-voutilainen"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4286R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4286r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Two Scheduling Domains and One Throwing Trapdoor",
    "wireHeadline": "Falco and Voutilainen Join Forces in P4286R0 to Scope Coroutine Continuation Loops",
    "summary": "Former executor rivals Vinnie Falco and Ville Voutilainen present P4286R0 to SG1 and LEWG as an informational note separating hosted coroutine continuation loops from fallible work submission in `std::execution`. While proving that inline error fallback breaks thread affinity, the paper exposes how P4003R4's potentially throwing executor signature risks `std::terminate` across `noexcept` I/O boundaries.",
    "takeaways": [
      "**Inline Fallback Data Races:** Resuming a suspended coroutine inline with a `std::error_code` when rescheduling fails runs error handling after `co_await` and local RAII destructors off-context, repeating the affinity collision that forced P3941R4 to mandate an infallible scheduler for the C++26 task.",
      "**Throwing Continuation Submission Hazard:** P4003R4 permits potentially throwing submission behind its type-erased executor reference for allocating bridges like P4435R0, turning allocation or queue failures inside `noexcept` I/O callbacks into `std::terminate` and forcing structured-concurrency scopes to maintain manual rollback code.",
      "**Intrusive Loop Lifecycle Rules:** Unbounded intrusive loops enforce backpressure through explicit pre-launch admission gates and awaited compute offloads, while tearing down leftover queued chains via destructors after worker threads join so shutdown cleanup belongs in RAII guards."
    ],
    "artworkCaption": "Separating fallible `std::execution` work queues from affinity-bound `co_await` event loops in P4286R0 reveals why companion proposal P4003R4 must enforce `noexcept` continuation submission at compile time.",
    "artwork": "assets/artwork/p4286r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway yard separating a gated timber freight siding from an elevated HOME LOOP railcar track where a machinist bolts a NOEXCEPT trapdoor shut."
  },
  {
    "paperId": "P4288R3",
    "mailing": "2026-12",
    "paperTitle": "Stop the Decay",
    "authors": [
      "Robert Leahy"
    ],
    "authorSlugs": [
      "robert-leahy"
    ],
    "groups": [
      "SG1",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4288R3/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4288r3.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Stop the Decay Stops Halfway",
    "wireHeadline": "P4288R3 Pushes C++29 Sender Reference Preservation Despite Silent C++26 Breakage",
    "summary": "Robert Leahy's P4288R3 preserves reference completions across suspension points in selected `std::execution` algorithms, reaching LEWG for C++29 after SG1's 5-0-1-0-0 Búzios poll on revision 2. Despite a strong structured-concurrency rationale, the proposal silently alters valid C++26 behavior, leaves half the library still decaying, exposes GPU-hostile `std::tuple` and `<meta>` dependencies, and contains mechanical wording bugs.",
    "takeaways": [
      "**Silent C++26 breakage:** Forwarding raw references turns valid C++26 `when_all` pipelines into silent aliasing undefined behavior on recompile while exposing detached `spawn_future` scopes and cross-scheduler `continues_on` hops to lifetime and data-race hazards.",
      "**Incomplete library coverage:** P4288R3 diagnoses decay-copying across roughly a dozen `std::execution` algorithms yet updates only four direct facilities, leaving value and error continuations, variant-wrapped `when_all`, and optional-on-stop adaptation still decaying.",
      "**Toolchain and wording defects:** The proposed plumbing exposes GPU-hostile `std::tuple` return types in completion storage, couples `<meta>` reflection into the execution header, and ships wording errors that reject error and cancellation completions in `continues_on`."
    ],
    "artworkCaption": "Heading to LEWG after a 5-0-1-0-0 SG1 poll at Búzios, P4288R3 stops reference decay across half of `std::execution` while silently turning valid C++26 sender pipelines into aliasing hazards.",
    "artwork": "assets/artwork/p4288r3-artwork.jpg",
    "artworkAlt": "Graphite illustration of a half-converted waterworks hall where a shared reservoir drains beneath a mismatched gear coupling beside untouched copy tanks."
  },
  {
    "paperId": "P4289R0",
    "mailing": "2026-12",
    "paperTitle": "Addressing to_address(optional)",
    "authors": [
      "Nevin Liber"
    ],
    "authorSlugs": [
      "nevin-liber"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4289R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4289r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "An Accidental Pointer Conversion on Optional That Refuses to Stay Simple",
    "wireHeadline": "P4289R0 Weighs Outlawing Accidental std::to_address Fallback on C++ Optionals",
    "summary": "Entering LEWG review after P4189R0 added `get_ptr` for C++29, Nevin Liber's P4289R0 addresses how `std::to_address` compiles on `std::optional` via `operator->` yet triggers undefined behavior when empty. Liber favors a compile error over returning null, weighing a source break for guarded C++20 callers against `std::pointer_traits` constraints, header coupling, and `std::expected` parity.",
    "takeaways": [
      "**Deep Constness Breaks Parity:** Because `std::to_address` takes its argument by const reference and a value `std::optional` applies deep constness on `operator->`, passing a mutable value optional yields a pointer to const rather than matching `get_ptr`.",
      "**Specification and Header Traps:** Deleting the `std::pointer_traits` hook still falls back to `operator->`, asserting inside a well-formed trait breaks constraint checks, and overloading `std::to_address` tangles the freestanding optional header with the memory header.",
      "**Guarded Code and Scope:** Outlawing the call breaks existing C++20 code that tests engagement before calling `std::to_address`, so LEWG needs real-world usage data and a plan that also covers C++23's `std::expected`."
    ],
    "artworkCaption": "A deep-const `std::optional` slips through `std::to_address` via `operator->`, forcing LEWG to weigh breaking guarded C++20 callers against entangling `std::pointer_traits` constraint checks and freestanding library headers.",
    "artwork": "assets/artwork/p4289r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of an engineer closing an iron gate on a fallback sluice holding an empty cylinder, cracking a guarded conduit beside tangled piping."
  },
  {
    "paperId": "P4313R2",
    "mailing": "2026-12",
    "paperTitle": "Bitmask operations for enums",
    "authors": [
      "Iliya Guterman",
      "Anthony Williams"
    ],
    "authorSlugs": [
      "iliya-guterman",
      "anthony-williams"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4313R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4313r2.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Deleting Thirty Lines of Bitmask Boilerplate Should Not Require a New Compiler Engine",
    "wireHeadline": "P4313R2 Swaps Enum Bitmask Templates for Early Code Injection and Broken Wording",
    "summary": "P4313R2 by Iliya Guterman and Anthony Williams proposes generating seven bitwise operators for any `enum class` annotated with `std::bitmask_type` in a new `<bitmask>` header. After namespace lookup and integer promotion critiques sank P4313R1's global templates, this revision pivots to P4380R1 token-sequence code injection while shipping uncompiled wording aimed prematurely at LWG before LEWG has polled the design.",
    "takeaways": [
      "**Prototype Injection Dependency:** Fixing P4313R1's argument-dependent lookup failure via P4380R1 token-sequence injection ties a small utility annotation to an early EWG R1 prototype that exists only on Barry Revzin's personal Clang fork.",
      "**Uncompiled Proposed Wording:** The specification drops negation and fails to compile on enums backed by `bool`, produces ill-formed member operators for any `enum class` nested inside a class, fails on local enums, and omits freestanding `<bitmask>` support.",
      "**Unexamined Wrapper Alternative:** P4313R2 targets LWG before LEWG has ever polled the paper, skipping any comparison against a C++20 bitmask wrapper template that works across current toolchains and supports clean conditional flag tests."
    ],
    "artworkCaption": "Eliminating thirty lines of `enum class` bitmask boilerplate in P4313R2 trades hand-written bitwise operators for an experimental P4380R1 code-injection engine and proposed wording that fails to compile.",
    "artwork": "assets/artwork/p4313r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of a small FLAGS wall toggle switch wired through massive armored conduits into a scaffolding-ringed PROTOTYPE reactor beside a broken schematic and empty inspection desk."
  },
  {
    "paperId": "P4320R2",
    "mailing": "2026-12",
    "paperTitle": "std::execution::sequence",
    "authors": [
      "Robert Leahy"
    ],
    "authorSlugs": [
      "robert-leahy"
    ],
    "groups": [
      "SG1",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4320R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4320r2.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "When sequence Stops Acting Like a Semicolon",
    "wireHeadline": "P4320R2 Recasts std::execution::sequence as a Serial when_all, Breaking Library Parity",
    "summary": "In the December 2026 post-Búzios mailing, Robert Leahy's P4320R2 recasts `std::execution::sequence` from the side-effect primitive in libunifex and stdexec into a serial `std::execution::when_all` that concatenates every child's values. Entering SG1 and LEWG review unshipped, R2 depends on unapproved C++29 paper P4288R3, contradicts its own reachability prose, and leaves lazy connection costs unmeasured.",
    "takeaways": [
      "**Breaking Library Parity:** R2 replaces the semicolon-style contract in libunifex and stdexec with pack-wide value concatenation, holding intermediate results until completion while rejecting multi-signature final senders to prevent Cartesian signature blowups.",
      "**Normative Wording Defects:** The specification permits zero-value children despite prose forbidding them, bypasses its reachability predicate when querying the value completion scheduler, and omits environment-tuple construction from the operation-state constructor's `noexcept` clause.",
      "**Lazy Connection Costs:** Connecting trailing senders mid-flight inside a shared `std::variant` runs setup work on predecessor completion threads, demands copy-constructible multi-shot trailing senders on lvalue connection, and injects try-catch paths whenever connection can throw."
    ],
    "artworkCaption": "Recasting `std::execution::sequence` from a side-effect semicolon into a serial `std::execution::when_all` trades existing library parity and predictable eager setup for unshipped value concatenation and mid-flight connection.",
    "artwork": "assets/artwork/p4320r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of rail workers riveting a SEQUENCE plaque beside a semicolon, coupling a loaded flatcar over a pit before a STOP bumper and isolated carriage."
  },
  {
    "paperId": "P4324R1",
    "mailing": "2026-12",
    "paperTitle": "Exploration of a more library-oriented approach to contracts",
    "authors": [
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "ville-voutilainen"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4324R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4324r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Serious Contracts Prototype Arriving in the Wrong Timeline",
    "wireHeadline": "P4324R1 Pitches Library Control Objects to Replace C++26 Core-Language Contracts",
    "summary": "Weeks after WG21 voted 90 to 41 at Búzios to retain C++26 Contracts, Ville Voutilainen's P4324R1 asks EWG to replace core-language contract evaluation with `constexpr` library control objects invoked through `operator()`. Revision 1 adds build-time replacement in a live GCC fork, yet its reversed `pre` defaults break C++26 compatibility unless Contracts is removed from C++26.",
    "takeaways": [
      "**Configurable control objects:** Revision 1 passes the build's evaluation semantic into `constexpr` control objects and adds opt-in replaceability, letting builders redirect plain third-party assertions to custom `operator()` policies while keeping vendor source intact.",
      "**Header and ODR hazards:** Routing plain `pre` through `<contracts>` taxes freestanding headers, while swapping constification rules across translation units risks ill-formed builds and silent one-definition-rule divergence across object files and shared libraries.",
      "**Incompatible C++26 trajectory:** Because P4324R1 reuses P4451R2's angle-bracket syntax while reversing P2900R14's constification and exception defaults, adopting it requires removing Contracts from C++26, writing formal wording, and proving ABI stability beyond a single GCC fork."
    ],
    "artworkCaption": "P4324R1 hands the angle-bracket `pre` syntax locked in at Búzios over to `constexpr` library control objects, trading compiler-baked contract semantics for extensible `operator()` dispatch on a collision course with C++26.",
    "artwork": "assets/artwork/p4324r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of an engineer inserting an external cartridge into a suspended CONTROL switchbox hovering above a riveted BASELINE railway junction beside a disconnected throw-rod."
  },
  {
    "paperId": "P4329R1",
    "mailing": "2026-12",
    "paperTitle": "variant_sender",
    "authors": [
      "Robert Leahy"
    ],
    "authorSlugs": [
      "robert-leahy"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4329R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4329r1.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Needed Asynchronous Sum Type That Cannot Move",
    "wireHeadline": "P4329R1 Brings variant_sender to LEWG With Wording Bugs That Break Move-Only Senders",
    "summary": "Robert Leahy's P4329R1 proposes `variant_sender` in `std::execution` for C++29 to hold heterogeneous asynchronous branches on the stack, reaching LEWG after a 4-3-0-0-0 SG1 poll in Búzios. Before advancing, the wording needs fixes for defects that suppress move construction, trigger hard `connect` errors, and erase completion schedulers in R1's attribute fallback.",
    "takeaways": [
      "**Suppressed move constructor:** Deleting copy assignment suppresses the implicit move constructor, breaking sender concept satisfaction for move-only branches and silently copying copyable alternatives on move.",
      "**Fragile connection constraints:** Checking only environment completion signatures on `connect` causes hard instantiation errors with mismatched receivers, alongside two syntax typos that show the wording still needs a real compiler pass.",
      "**Ergonomic and attribute traps:** An `explicit` constructor pushes callers into awkward branch returns, while R1's exact-type attribute check drops into a fallback wrapper that erases completion schedulers whenever sender adapters use distinct attribute types."
    ],
    "artworkCaption": "P4329R1 promises zero-allocation branching for `std::execution`, yet a deleted copy assignment operator leaves move-only `variant_sender` pipelines stalled on the stack before LEWG review even begins.",
    "artwork": "assets/artwork/p4329r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway freight carriage pinned immovable by a vertical locking post beside a branching track junction and jammed downstream coupler."
  },
  {
    "paperId": "P4333R1",
    "mailing": "2026-12",
    "paperTitle": "Asynchronous main",
    "authors": [
      "Ian Petersen",
      "Jessica Wong",
      "Robert Leahy"
    ],
    "authorSlugs": [
      "ian-petersen",
      "jessica-wong",
      "robert-leahy"
    ],
    "groups": [
      "SG1",
      "EWG",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4333R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4333r1.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Asynchronous main Does Not Survive Contact With Its Own Examples",
    "wireHeadline": "P4333R1 Asynchronous main Proposal Collides With C++26 Completion Rules",
    "summary": "Following SG1's Búzios request for motivation on P4333R0, P4333R1 by Ian Petersen, Jessica Wong, and Robert Leahy lets `main` return a sender by synthesizing a compiler wrapper around `std::this_thread::sync_wait`. Yet coupling `main` to `<execution>` while rejecting stopped completions breaks both coroutine `main` with `std::execution::task` and the paper's own `std::execution::when_all` showcase under C++26 rules.",
    "takeaways": [
      "**Heavy toolchain coupling:** Tying `main` to `<execution>` attaches every C++ front end to the standard library's heaviest concurrency header and unconditional exception-rethrowing logic to save roughly two lines of startup glue that the authors' own NVIDIA prototype handles in a plain header.",
      "**Wording breaks showcase code:** C++ rules bar deduced return types on coroutines, while rejecting stopped completions disqualifies both `std::execution::task` and the paper's own `std::execution::when_all` example alongside wording bugs for forever-running senders and convertible integer errors.",
      "**Shutdown needs stopped completion:** Production services configure flags, logging, and execution contexts in ordinary `main` and wire operating-system termination signals into cancellation, relying on the exact stopped completion channel that P4333R1 shuts out."
    ],
    "artworkCaption": "Coupling `main` to `<execution>` pulls heavy C++26 concurrency machinery into compiler front ends while rejecting the stopped completions that `std::execution::task`, `std::execution::when_all`, and graceful shutdown require.",
    "artwork": "assets/artwork/p4333r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of heavy machinery bolted into a stone doorway marked MAIN, feeding twin conduits to a steaming gear showcase beside a capped STOP valve."
  },
  {
    "paperId": "P4340R1",
    "mailing": "2026-12",
    "paperTitle": "Extending constant template parameter support by customizing std::meta::reflect_constant",
    "authors": [
      "Barry Revzin"
    ],
    "authorSlugs": [
      "barry-revzin"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "reflection-and-compile-time",
    "categoryLabel": "Reflection & Compile-Time",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4340R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4340r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Cutting Out the Middleman on Constant Template Parameters",
    "wireHeadline": "EWG Defers P4340R1 Constant Template Parameter Hook to C++29 in 13 to 24 Vote",
    "summary": "Barry Revzin's P4340R1 proposes `operator template`, a seventh special member function letting classes with private members or custom `consteval` canonicalization serve as constant template arguments. Deferred from C++26 in a 13 to 24 Búzios EWG vote behind P3861R1, the Clang- and GCC-prototyped design enters C++29 facing ABI mangling choices and P4484R0's `<meta>` syntax challenge.",
    "takeaways": [
      "**Direct reflection canonicalization:** P4340R1 lets private-member classes default `operator template` for member-wise equivalence, lets custom `consteval` definitions return reflected static constants for types like `std::inplace_vector`, and normalizes string-literal pointers with intact array provenance.",
      "**Symbol mangling compatibility:** Because defaulted definitions mangle private subobjects directly while user-provided definitions mangle the returned static variable, GCC, Clang, MSVC, and EDG must coordinate vendor strategies and preserve C++26 P3861R1 binary compatibility.",
      "**Header weight versus syntax:** Spelling the hook as `operator template` adds an implicit seventh special member to C++29 reflection queries, yet lets foundational and freestanding types opt in through core grammar alone while P4484R0's conversion alternative couples basic value headers to `<meta>`."
    ],
    "artworkCaption": "Deferred from C++26 in a 13 to 24 Búzios vote, P4340R1 cuts out synthetic serialization protocols with `operator template`, giving C++29 a full cycle to lock down cross-vendor symbol mangling.",
    "artwork": "assets/artwork/p4340r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a mint foundry where a casket bypasses a clerk's scales toward a canonical ingot and a hand-clamped ABI coining press."
  },
  {
    "paperId": "P4343R2",
    "mailing": "2026-12",
    "paperTitle": "Adding clear() to Container Adaptors",
    "authors": [
      "Shubham Avasthi"
    ],
    "authorSlugs": [
      "shubham-avasthi"
    ],
    "groups": [
      "LEWGI"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4343R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4343r2.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Adding `clear()` to Container Adaptors Is Easy to Like and Almost Ready",
    "wireHeadline": "P4343R2 Brings Constrained clear() to Standard Container Adaptors Ahead of LEWGI Review",
    "summary": "Shubham Avasthi's P4343R2 adds a constrained `clear()` member function to standard stacks, queues, and priority queues, letting callers empty adaptors while keeping custom allocators and stateful comparators intact. Now queued for LEWGI on its second revision, the proposal protects minimal custom containers with `requires` while needing `std::deque` capacity and wording fixes before LWG.",
    "takeaways": [
      "**Backing Container Reality:** Calling `clear()` retains buffer capacity for `std::vector`-backed priority queues while keeping stateful comparators and custom allocators intact, whereas default `std::deque` queues and stacks release most or all block storage across major standard libraries.",
      "**Constrained Custom Compatibility:** Gating `clear()` with a `requires` clause lets minimal custom containers survive explicit template instantiation on GCC and Clang, steering clear of LWG 4261 breakage while avoiding slow element-by-element pop fallbacks.",
      "**Remaining Wording Polish:** The header-only addition preserves existing ABI layouts and symbols, leaving four draft fixes before LWG review covering a feature-test macro, separate priority-queue postcondition wording, conditional `noexcept` throw behavior, and P3372R3's C++26 `constexpr` history."
    ],
    "artworkCaption": "P4343R2 replaces awkward pop loops and subclassing tricks with a constrained `clear()`, keeping `std::vector` priority-queue buffers warm even as default `std::deque` adaptors still release block storage.",
    "artwork": "assets/artwork/p4343r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of a waterworks engineer pulling a CLEAR lever to flush a riveted tank, dropping segmented blocks beside a REQUIRES interlock shielding an unvalved vessel."
  },
  {
    "paperId": "P4355R2",
    "mailing": "2026-12",
    "paperTitle": "Floating-point std::saturating_cast",
    "authors": [
      "Jan Schultke",
      "Matt Borland"
    ],
    "authorSlugs": [
      "jan-schultke",
      "matt-borland"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "numerics-and-performance",
    "categoryLabel": "Numerics & Performance",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4355R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4355r2.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Floating-Point Saturating Casts Survived SG6 in Better Shape Than Their Wording",
    "wireHeadline": "P4355R2 Drops C Math Errors on Floating-Point Saturating Casts, Leaves Wording Gaps",
    "summary": "Jan Schultke and Matt Borland's P4355R2 extends `std::saturating_cast` in `<numeric>`, plus its pending `<simd>` overload, to clamp floating-point values to integer bounds and map NaN to zero for C++29. After SG6 pushback in Búzios, R2 drops C math error rules for clean freestanding `constexpr` evaluation, leaving R1 wording leftovers and compiler builtin support for LEWG.",
    "takeaways": [
      "**Freestanding compile-time semantics:** Following SG6 review in Búzios, P4355R2 drops `errno` and hosted C math error conventions so freestanding and `constexpr` calls map both quiet and signaling NaNs directly to zero.",
      "**Unfinished wording cleanup:** The R2 wording still carries a stale LWG 4601 note, omits the promised rule leaving hardware floating-point exceptions unspecified across ARM64, AVX10.2, and x86-64 fallbacks, and pairs with sample code that still rejects signaling NaNs via P3935R3.",
      "**Toolchain and hardware lowering:** Delivering single-instruction codegen on ARM64, WebAssembly, and AVX10.2 while handling baseline x86-64, RISC-V, and extended float and 128-bit integer types will require dedicated builtins across Clang, GCC, and MSVC rather than LLVM IR intrinsics alone."
    ],
    "artworkCaption": "After SG6 freed `std::saturating_cast` from hosted C math error rules in Búzios, P4355R2 bridges single-instruction hardware clamping and C++29 `constexpr` safety once its leftover R1 wording catches up.",
    "artwork": "assets/artwork/p4355r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of a municipal waterworks sluice gate labeled LIMIT and ZERO clamping rushing water, with an unbolted manifold, an unfinished drafting sheet, and three turbines."
  },
  {
    "paperId": "P4366R0",
    "mailing": "2026-12",
    "paperTitle": "serial_gate: a first step towards non-local concurrency",
    "authors": [
      "Lucian Radu Teodorescu"
    ],
    "authorSlugs": [
      "lucian-radu-teodorescu"
    ],
    "groups": [
      "SG1",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4366R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4366r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "What serial_gate Leaves Out of Async Mutual Exclusion",
    "wireHeadline": "P4366R0 Pitches C++29 serial_gate for std::execution Amid Waiter and ABI Risks",
    "summary": "Spun out of P4215R0 after an 11-0-0-0-0 SG1 vote at Brno, P4366R0 by Lucian Radu Teodorescu, Dietmar Kühl, and Ruslan Arutyunyan sketches `serial_gate` as a scope-based `std::mutex` alternative for C++29 `std::execution`. Entering SG1 and LEWG with placeholder wording atop shifting P3955 scopes, it postpones hard answers on waiter cancellation, starvation, inline draining, freestanding builds, and ABI layout.",
    "takeaways": [
      "**Uncancellable waiter queues:** Queued acquisitions remain pinned in the waiting set until every preceding holder finishes, stalling timeout cleanup behind slow peers and calling `std::terminate` if a gate is destroyed with work outstanding.",
      "**Concrete class ABI risk:** Leaving admission order unspecified lets the Beman prototype's two-word last-in-first-out stack starve older requests, while freezing `serial_gate` as a concrete class makes retrofitting fair or cancellable queues an ABI break for libstdc++, libc++, and MSVC.",
      "**Shifting P3955 dependency:** P4366R0 arrives with placeholder wording and examples using P3955R1's superseded argument order while P3955R3 still awaits LEWG review after a narrow 4-2-0-0-0 SG1 vote on P3955R2."
    ],
    "artworkCaption": "Binding `serial_gate` release to P3955 scopes ties unlock safety directly to work completion, even as uncancellable queues, inline handoffs, and concrete class layout test C++29's asynchronous foundation.",
    "artwork": "assets/artwork/p4366r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of barges queued behind a chained iron canal sluice gate labeled SERIAL while masons seal a narrow gear housing above engineers shifting foundation timbers."
  },
  {
    "paperId": "P4384R0",
    "mailing": "2026-12",
    "paperTitle": "An Open Letter to the Creator of C++",
    "authors": [
      "John Lakos"
    ],
    "authorSlugs": [
      "john-lakos"
    ],
    "groups": [
      "EWG",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4384R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4384r0.pdf",
    "publishedAt": "2026-12-18",
    "model": "gemini-4-neon-1m-high",
    "headline": "Seven Chapters Under Construction and Nine Thousand Scored Emails",
    "wireHeadline": "John Lakos Releases Unfinished P4384R0 Open Letter Over C++26 Contracts Dispute",
    "summary": "In P4384R0, John Lakos answers Bjarne Stroustrup's P4334R0 contracts critique with C++17 `std::pmr` history and automated sentiment scores across 9,083 reflector emails, leaving seven of ten chapters marked \"UNDER CONSTRUCTION.\" Published after C++26 failed its October enquiry ballot and WG21 added an always-enforced contract label (P4451R2) in Búzios, the letter confuses reflector endurance with National Body ratification.",
    "takeaways": [
      "**Mismatched Allocator Precedent:** Unlike `std::pmr` (P0220R1), which matured in a Technical Specification backed by benchmark data (P0089R0), P2900R14 contracts entered the enquiry ballot directly amid out-of-tree Clang and EDG forks, Microsoft's P3506R0 objection, and field trials (P4433R1) centered on `contract_assert` rather than interface `pre` and `post` checks.",
      "**Skewed Reflector Sentiment Tally:** Lakos's automated classifiers score design-repair proposals as pro support while the methodology appendix remains an empty stub, yet his own tables show pro reflector share falling from 85% in Phase 1 to 64% in Phase 4 with paper authors split six to five.",
      "**ISO Ratification Authority:** Sovereign National Bodies ratify the standard, and after C++26 failed its October enquiry ballot at 13 yes to 9 no overall with ten National Bodies asking to pull contracts, WG21 rushed P4451R2's always-enforced contract label and macro updates (N5071) into the revised draft in Búzios."
    ],
    "artworkCaption": "P4384R0 pairs seven \"UNDER CONSTRUCTION\" chapters with 9,083 scored reflector emails in the post-Búzios mailing after C++26 failed its enquiry ballot and WG21 added P4451R2's always-enforced contract label.",
    "artwork": "assets/artwork/p4384r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a neoclassical council table where a sealed ballot urn outweighs coiled tally tape beside an open blank-chaptered manuscript and a mechanical letter-counting machine."
  },
  {
    "paperId": "P4385R0",
    "mailing": "2026-12",
    "paperTitle": "Hearing Each Other's Needs in WG21",
    "authors": [
      "John Lakos"
    ],
    "authorSlugs": [
      "john-lakos"
    ],
    "groups": [
      "SG21",
      "SG23",
      "EWG",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4385R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4385r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Scoring the Room While the Ballot Fails",
    "wireHeadline": "John Lakos Pitches Twelve-Step WG21 Requirements Matrix Amid C++26 Ballot Dispute",
    "summary": "In P4385R0, John Lakos trims his earlier process manuals into a twelve-step, three-symbol compliance matrix for SG21, SG23, EWG, and LEWG, published after Búzios with six of ten chapters under construction. Citing C++26 Contracts (P2900R14) as National Bodies disapproved the C++26 enquiry ballot shows how chair-curated grids entrench subgroup incumbents while ISO passage requires multi-toolchain proof and National Body agreement.",
    "takeaways": [
      "**Leaner Requirements Grid:** Replacing the sprawling scoring rubrics of P3004R0 and P3005R0 with three visual marks and a fixed status-quo column gives early EWG and LEWG explorations a practical worksheet similar to the P2754R0 analysis of uninitialized locals.",
      "**Chair Framing Power:** Delegating requirement wording and pre-filled cell scores to chair designates shifts the burden of proof onto minority dissenters while letting a straw-poll room score an experimental fork just as green as multi-toolchain production experience.",
      "**Subgroup Incumbency Trap:** Gating later proposals on compatibility with minuted study-group candidates sidelines small delegations and mirror committees, even though sovereign ISO/IEC DIS 14882 enquiry votes remain independent of internal straw polls, as ten National Bodies showed by asking to remove C++26 Contracts."
    ],
    "artworkCaption": "P4385R0's pre-filled three-symbol compliance matrix promises orderly subgroup consensus even as a disapproved ISO enquiry ballot and WG21's 90-to-41 Búzios vote expose a deeper C++26 divide.",
    "artwork": "assets/artwork/p4385r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a civic hall where a clerk trims papers beside a pre-filled LEDGER and BASELINE rail while an overflowing BALLOT box spills disapproval slips."
  },
  {
    "paperId": "P4390R1",
    "mailing": "2026-12",
    "paperTitle": "stopped_by",
    "authors": [
      "Robert Leahy"
    ],
    "authorSlugs": [
      "robert-leahy"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4390R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4390r1.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Pipeable Cancellation Adaptor You Cannot Safely Pipe",
    "wireHeadline": "P4390R1 Clears SG1 for C++29 Despite Broken Pipe Composition and Spec Bugs",
    "summary": "Robert Leahy's P4390R1 proposes `stopped_by` to manage asynchronous cancellation for C-style APIs in `std::execution`, reaching LEWG for C++29 after a unanimous 4-5-0-0-0 SG1 vote in Búzios. Yet placing any ordinary adaptor between the C wrapper and `stopped_by` silently turns cancellation into a no-op, while four specification defects and three unadopted dependencies favor experimental incubation first.",
    "takeaways": [
      "**Fragile pipe composition:** Because the stop factory derives its opaque C closure key from the direct child sender's operation state, inserting any intermediate adaptor compiles cleanly while silently turning cancellation into a no-op.",
      "**Unchecked wording defects:** Four specification bugs cleared SG1 unaddressed, including a missing `noexcept` check on invoking the stop-request factory that triggers `std::terminate` if it throws and a const lvalue check that rejects the paper's own rvalue classifier example.",
      "**Premature dependency stack:** P4390R1 relies on three unadopted papers from the same author (P4191R1, P4288R3, and P4354R0), unshipped C++26 reflection checks, an unmerged prototype pull request, and an unmerged c-ares cancellation patch."
    ],
    "artworkCaption": "SG1 sent P4390R1 forward 4-5-0-0-0, yet `stopped_by` ties cancellation to its direct child's operation-state address and silently breaks the moment another adaptor enters the pipeline.",
    "artwork": "assets/artwork/p4390r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a waterworks pipeline where pulling a STOP lever grips an inserted middle spool while water surges through the open pump beside stacked loose fittings."
  },
  {
    "paperId": "P4397R0",
    "mailing": "2026-12",
    "paperTitle": "2026-10 Library Evolution Poll Outcomes",
    "authors": [
      "Inbal Levi",
      "Fabio Fracassi",
      "Andreas Weis",
      "Corentin Jabot"
    ],
    "authorSlugs": [
      "inbal-levi",
      "fabio-fracassi",
      "andreas-weis",
      "corentin-jabot"
    ],
    "groups": [
      "LEWG",
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4397R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4397r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Twenty-Two Voters, Three Library Proposals, and One Already in C++29",
    "wireHeadline": "October LEWG Polls Send Bit-Cast, Slice View, and SIMD Mask Papers to LWG",
    "summary": "P4397R0 reports Library Evolution's October 2026 electronic polls, where twenty-two voters sent three C++29 proposals to wording review: P3969 on `std::bit_cast` padding, P3216 on `views::slice`, and P3440 on a `std::simd` mask helper. Although `views::slice` already entered the C++29 draft at Búzios, the outcomes expose trade-offs around ABI-dependent errors, inherited preconditions, stripped `noexcept`, and polling on superseded drafts.",
    "takeaways": [
      "**Target ABI Portability:** P3969 turns guaranteed-padding `std::bit_cast` calls into compile-time errors rather than undefined behavior, meaning templates over `long double` or padded structs can compile on Windows or ARM64 yet fail on x86-64 Linux once compilers implement the check.",
      "**Inherited Slice Preconditions:** Defining `views::slice` in P3216R6 by composing existing drop and take views avoids adding a new ABI type, yet silently triggers undefined behavior under LWG 3738 whenever a caller passes a negative start index or an inverted interval.",
      "**Narrow Contract Friction:** Stripping `noexcept` from P3440's register-level `std::simd` mask builder to preserve throwing precondition checks on negative counts penalizes freestanding and exception-free code for a primitive that already clamps oversized inputs."
    ],
    "artworkCaption": "Twenty-two voters kept the C++29 library pipeline moving in P4397R0, advancing `std::bit_cast`, `views::slice`, and `std::simd` proposals whose subtle ABI and precondition trade-offs outpaced the paperwork.",
    "artwork": "assets/artwork/p4397r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of four clerks tallying counters beside a QUORUM box while three steel gauges slide past a crossed-out DRAFT stack into an ADOPTED vault."
  },
  {
    "paperId": "P4398R1",
    "mailing": "2026-12",
    "paperTitle": "views::trim and views::trim_while",
    "authors": [
      "Anish Aggarwal"
    ],
    "authorSlugs": [
      "anish-aggarwal"
    ],
    "groups": [
      "LEWGI"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4398R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4398r1.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Useful Trimmer With Four Bugs SG9 Walked Right Past",
    "wireHeadline": "C++29 Range Trimmers in P4398R1 Head to LEWGI With Four Wording Bugs Missed by SG9",
    "summary": "Anish Aggarwal's P4398R1 proposes `views::trim` and `views::trim_while` for `<ranges>` in C++29, preserving contiguity and sized-range support so trimmed slices convert directly to `std::string_view`. Although SG9 unanimously forwarded the initial revision in Búzios, the paper reaches LEWGI needing fixes for four wording bugs, including an ABI-leaking internal functor, plus adaptor-naming decisions and an MSVC verification pass.",
    "takeaways": [
      "**Contiguity and sizing:** By returning the base range's own iterators and computing size via iterator subtraction when supported, `trim_view` preserves contiguity and converts directly to `std::string_view` in one expression.",
      "**Wording and ABI defects:** Seven SG9 voters forwarded the specification untouched with four bugs: `views::trim` baking a private helper functor into `trim_view` ABI signatures, a mutable predicate call in the trailing scan, a duplicate check on single-element results, and an unnecessary backward scan for emptiness.",
      "**Whitespace scope and testing:** Because `views::trim` matches a single value, stripping spaces, tabs, and newlines requires a `views::trim_while` predicate, while LEWGI and LEWG still need to lock down the adaptor names and see clean test runs on MSVC and MS STL alongside GCC and Clang."
    ],
    "artworkCaption": "P4398R1 preserves contiguous iterators so trimmed `<ranges>` slices convert straight to `std::string_view`, yet SG9's unanimous seven-vote pass left four wording bugs for Library Evolution to catch.",
    "artwork": "assets/artwork/p4398r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a senior craftsman inspecting exposed gears leaking through a cracked dual-blade paper trimmer marked PASSED on a wooden workbench."
  },
  {
    "paperId": "P4408R1",
    "mailing": "2026-12",
    "paperTitle": "Implicit Conversions Between Integer Representation Types",
    "authors": [
      "Mateusz Pusz"
    ],
    "authorSlugs": [
      "mateusz-pusz"
    ],
    "groups": [
      "SG6",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "numerics-and-performance",
    "categoryLabel": "Numerics & Performance",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4408R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4408r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Fixing Silent Integer Wraparound in C++29 Quantities Costs Small Types Dearly",
    "wireHeadline": "P4408R1 Weighs Narrowing Integer Rules and Exact Comparisons for C++29 Quantities",
    "summary": "In P4408R1 for SG6 and LEWG, Mateusz Pusz proposes blocking narrowing conversions between built-in integer representations and adopting `std::cmp_less` comparisons in P3045R10's C++29 quantities library. Implemented in mp-units v3 ahead of formal wording, the narrowing check closes a `std::chrono::duration` blind spot, though integer promotion forces heavy `value_cast` friction onto 8-bit and 16-bit arithmetic.",
    "takeaways": [
      "**Width beats conversion rank:** Applying C++ list-initialization narrowing strictly between built-in integers preserves integer-to-floating-point ergonomics and keeps fixed-width aliases portable across Windows and 64-bit Linux, rejecting code only on platforms where truncation can actually happen.",
      "**Small-integer promotion fallout:** Because integer promotion widens every 8-bit and 16-bit addition to a signed int, routine `std::int16_t` sums and plain-literal initializations demand explicit `value_cast` calls while same-type unit-scaling wraparound still compiles silently.",
      "**Exact comparison library snags:** Adopting `std::cmp_less` mathematics fixes mixed-signedness ordering in Poll 3, but blocking signed-to-unsigned common types breaks `std::ranges::less` concepts and preventing cross-unit scaling overflow implies wider or division-heavy math on 32-bit targets."
    ],
    "artworkCaption": "P4408R1 stops 100,000 metres from silently wrapping to -31,072 in `std::int16_t`, at the price of burying routine 16-bit sensor arithmetic under explicit `value_cast` calls.",
    "artwork": "assets/artwork/p4408r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a measurement bureau counter with a width arch, wraparound dial, twin pouring cups over a cast press, stacked slips, and an equal-arm balance."
  },
  {
    "paperId": "P4411R1",
    "mailing": "2026-12",
    "paperTitle": "Non-Negative Quantity Specifications",
    "authors": [
      "Mateusz Pusz"
    ],
    "authorSlugs": [
      "mateusz-pusz"
    ],
    "groups": [
      "SG6"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "numerics-and-performance",
    "categoryLabel": "Numerics & Performance",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4411R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4411r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "When Physics Refuses to Stay Positive in the Type System",
    "wireHeadline": "P4411R1 Proposes Non-Negative Quantity Tags for SG6 While Exposing Sign-Check Traps",
    "summary": "Split from P4185 after Brno, Mateusz Pusz's P4411R1 asks SG6 for three polls on `non_negative` and `possibly_negative` quantity tags, natural-zero point checks, bare-unit sign enforcement, and equation inference for C++29 quantities. Explicit tags must land before P4213 locks in SI definitions, while bare-unit checks hit operator-order traps under P4185R3 and inference misclassifies 21 signed ISQ quantities.",
    "takeaways": [
      "**Explicit Domain Tags:** Pairing `non_negative` with `possibly_negative` checks natural-zero points like Celsius in their common type while preserving signed extensions such as effective mass and negative spin temperature.",
      "**Sign Enforcement Hazards:** Tying bare units to contract-checked absolutes under P4185R3 makes validity depend on unit multiplication order, alters `auto` deduction under unary minus, and lets NaN inputs or observing contract modes pass values downstream.",
      "**Equation Inference Trap:** Auditing automatic domain inference across 390 ISQ definitions in mp-units removed 76 explicit tags while silently flipping 21 signed quantities, including mechanical energy, reactive power, and rotational displacement, to non-negative."
    ],
    "artworkCaption": "Explicit `non_negative` tags cleanly floor natural-zero points in P4411R1, whereas bare-unit checks and equation inference turn unit multiplication order and signed physics into type-system hazards.",
    "artwork": "assets/artwork/p4411r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a metrology workbench where a hand stamps weights above a ZERO rail beside a SIGNED pendulum, geared carriages, and a lifting pantograph."
  },
  {
    "paperId": "P4420R0",
    "mailing": "2026-12",
    "paperTitle": "Enterprise Codebase Constraints and Sovereign Ballot Review in ISO C++",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4420R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4420r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "One Corporate Build System Is Not International Consensus",
    "wireHeadline": "P4420R0 Challenges Corporate Room Headcount Ahead of Second C++26 Ballot",
    "summary": "Vinnie Falco's P4420R0 argues that headcount-weighted WG21 polls turned Bloomberg's legacy binary estate into general C++ constraints across `std::pmr`, trivial relocation, and Contracts before National Bodies disapproved the October 2026 Draft International Standard. After Búzios voted 90 to 41 against removing Contracts and rushed the P4451R2 `<contracts>` patch, sovereign SC 22 delegations face a second eight-week C++26 ballot.",
    "takeaways": [
      "**Rushed Contracts Seams:** Layering forty-eight-hour P4451R2 guaranteed checks onto P2900R14 legacy defaults pulls `<contracts>` into headers via ordinary name lookup, forbids template-dependent policy arguments where `noexcept` allows dependent expressions, and leaves mixed-flag inline link hazards across separately compiled libraries.",
      "**Arena Allocator Scars:** Accommodating non-propagating arena models left C++17 `std::pmr` with throwing cross-arena moves and undefined cross-arena swaps, and later pushed P2786R13 trivial relocation past maintainer warnings until Apple 64-bit ARM pointer-signing breakage and compiler opposition deferred it at Kona.",
      "**Sovereign Ballot Parity:** October's 12-to-8 enquiry disapproval reasserted SC 22 one-country-one-vote ratification authority under ISO's thirty-six-month project clock, though mirror committees should still verify claims from P4199R1's 23-paper campaign directly against the working draft."
    ],
    "artworkCaption": "WG21's 114-to-12 Croydon room momentum and P4451R2's forty-eight-hour `<contracts>` patch meet SC 22's one-country-one-vote standard after October's 12-to-8 C++26 ballot disapproval.",
    "artwork": "assets/artwork/p4420r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of an assayer chiseling a cracked PATCH seam on a civic balance scale weighing a gear-studded industrial block against equal sovereign seals labeled PARITY."
  },
  {
    "paperId": "P4423R1",
    "mailing": "2026-12",
    "paperTitle": "Strict contracts: conveyor functions and conveyor predicates",
    "authors": [
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "ville-voutilainen"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4423R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4423r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Strict Contracts After the First Real Audit",
    "wireHeadline": "Voutilainen Closes P4423R1 Strict Contract Escape Routes as Portability Questions Remain",
    "summary": "After Joshua Berne's P4445R0 teardown, Ville Voutilainen's EWG paper P4423R1 closes seven side-effect escape routes in his GCC strict-contracts prototype, using `conveyor` functions to convert 478 of 509 hardened libstdc++ checks. Yet tying compilation to unspecified flow proofs, viral liveness rules, and P4324's control objects leaves steep cross-compiler portability hurdles for C++29.",
    "takeaways": [
      "**Hardened library trial:** Marking 204 declarations across 44 libstdc++ headers with `conveyor` converts 478 of 509 hardened checks into strict assertions and lifts 60 into caller-checked preconditions, while 31 checks in atomics, smart pointers, filesystem paths, futures, and latches stay behind.",
      "**Viral liveness tax:** Every `conveyor` call demands compile-time object-liveness proofs that push callers taking a `std::vector` reference to add `conveyor` or trust assertions just to query size, even as pass-by-value views like `std::span` still smuggle writes.",
      "**Portability and P4324 coupling:** Leaving mandatory flow-proof boundaries \"To be supplied\" threatens cross-vendor portability across GCC, Clang, MSVC, and EDG, while tying strict predicates to P4324's replacement of C++26 contract evaluation raises the C++29 bar unnecessarily high."
    ],
    "artworkCaption": "Ville Voutilainen's P4423R1 seals seven side-effect escape routes in GCC's `conveyor` prototype, exposing the harder C++29 trade-off between declaration-checked contract proofs and portable compilation across toolchains.",
    "artwork": "assets/artwork/p4423r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a mechanic bolting flanges along a conduit labeled CONVEYOR beneath a lifted STRICT gauge while two inspectors debate unequal twin manometers."
  },
  {
    "paperId": "P4425R1",
    "mailing": "2026-12",
    "paperTitle": "Symbolic contracts",
    "authors": [
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "ville-voutilainen"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4425R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4425r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Proof Without Predicates and the Shadow Table Underneath",
    "wireHeadline": "P4425R1 Brings GCC Symbolic Contracts Prototype to EWG as Runtime Table Raises ABI Risks",
    "summary": "In P4425R1, Ville Voutilainen brings EWG a GCC prototype for `symbolic` typestate predicates, adding violation-handler routing, multi-argument relations, and separate identity and value tracking after Búzios. Its C++29 prospects depend on pending companion papers P4324R1 and P4423R1, while its mutex-guarded global runtime table diverges from static proofs and belongs in an optional sanitizer rather than the ABI.",
    "takeaways": [
      "**Value Representation Portability:** Requiring unique object representations for by-value class parameters turns `symbolic` predicates over `std::string_view` or container iterators into hard compile errors whenever debug or bounds-checked libraries add metadata or padding.",
      "**Global Table Divergence:** The cross-translation-unit runtime checker relies on one mutex-guarded hash table with ELF vague linkage, diverging from static proofs on by-value classes and leaking stale facts across reused addresses for free predicates on C structs or raw handles.",
      "**Companion Paper Dependencies:** Building on pending proposals P4324R1 and P4423R1 rather than P2900 directly means passing handles or internal pointers to ordinary functions outside `conveyor` kills symbolic facts and pushes unmigrated callers toward warnings or unproven escape hatches."
    ],
    "artworkCaption": "P4425R1 pairs single-translation-unit `symbolic` typestate proofs with a mutex-guarded global hash table underneath, revealing a compiler sanitizer dressed in compile-time contract syntax.",
    "artwork": "assets/artwork/p4425r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a cutaway classical hall where an airy proof desk sits above a padlocked subterranean shadow table overflowing with stale slips on unfinished piers."
  },
  {
    "paperId": "P4426R1",
    "mailing": "2026-12",
    "paperTitle": "Contracts for (member) function pointers",
    "authors": [
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "ville-voutilainen"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4426R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4426r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Function-Pointer Contracts That Vanish on First Copy",
    "wireHeadline": "P4426R1 Keeps Function-Pointer Contracts ABI-Neutral at the Cost of Lexical Fragility",
    "summary": "Ville Voutilainen's P4426R1 revises his EWG proposal for function-pointer preconditions and postconditions that preserve pointer layout and symbol mangling, narrowing P4426R0's scope to calls syntactically naming the declaration. Backed by a GCC prototype, the design protects C-style struct ABIs while exposing how copies, `typedef` aliases, and `std::invoke` bypass checking before EWG commits wording time.",
    "takeaways": [
      "**ABI-Neutral Call Checking:** Keeping contracts outside the type system preserves pointer layout, C ABI compatibility, and C++ symbol mangling for C-style dispatch structs, trading away the signature-level propagation offered by Lisa Lippincott's P3271 usage types.",
      "**Lexical Forwarding Gaps:** Checking fires only when a call expression syntactically names the pointer declaration, so copying a pointer or passing it through `qsort`, `std::invoke`, or `std::function` drops the contract while `typedef` aliases and callback arrays force manual declarator expansion.",
      "**Toolchain and ODR Risks:** Because contracts stay out of mangled symbols, cross-translation-unit redeclaration mismatches await specification for EWG, while the GCC prototype's mismatch warning ships disabled by default and relies on compiler-specific exact-match comparisons across GCC, Clang, and MSVC."
    ],
    "artworkCaption": "P4426R1 checks direct calls through C-style function-pointer structs at zero ABI cost, yet copying or forwarding a pointer into `qsort` or `std::invoke` leaves its contract behind at the declaration.",
    "artwork": "assets/artwork/p4426r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a slotted dispatch rack with a bolted caliper and tethered seal tag while a hand drops an unmarked token into a forwarding bin."
  },
  {
    "paperId": "P4427R1",
    "mailing": "2026-12",
    "paperTitle": "Configurable contracts for virtual functions",
    "authors": [
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "ville-voutilainen"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4427R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4427r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "What P4427R1 Actually Proves About Virtual-Function Contracts",
    "wireHeadline": "P4427R1 Prototypes Control-Object Virtual Contracts in GCC Amid C++29 Stalemate",
    "summary": "Weeks after EWG rejected C++26 virtual contracts in Búzios, Ville Voutilainen's P4427R1 configures virtual contract inheritance in GCC via P4324 control objects and verifies P4493R0's throwing handler split across `noexcept` overrides. Its outlined helpers handle private base access and covariant returns, yet C++29 adoption would displace P3097 and P3400 while shared-library ABI linkage and inheritance footguns remain unresolved.",
    "takeaways": [
      "**Outlined Base Predicates:** Compiling each base predicate into a standalone helper with base-class access rights handles private members and covariant returns while caller wrappers naturally preserve P4493R0's `noexcept` boundary.",
      "**Subcontracting Design Seams:** Polymorphic calls through base references still enforce unweakened caller preconditions, explicit base composition strips base control objects, and adding a single postcondition to an `override` silently drops inherited preconditions.",
      "**ABI and Governance Costs:** Outlined predicate helpers still await symbol-mangling and shared-library linkage rules, while adopting the paper in C++29 would require replacing P3097 and P3400 with Ville Voutilainen's experimental GCC control-object suite."
    ],
    "artworkCaption": "Ville Voutilainen's GCC prototype proves outlined virtual-contract helpers work inside a single translation unit, yet shared-library ABI seams and C++29's P3097 baseline keep it a laboratory experiment.",
    "artwork": "assets/artwork/p4427r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a riveted steel prototype cantilever truss with an INHERIT ratchet wheel, suspended helper cradle, and OVERRIDE plumb chains stopping short of a stone arch abutment."
  },
  {
    "paperId": "P4431R0",
    "mailing": "2026-12",
    "paperTitle": "Relocation Going Forward",
    "authors": [
      "Pablo Halpern"
    ],
    "authorSlugs": [
      "pablo-halpern"
    ],
    "groups": [
      "EWGI"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "tooling-modules-and-abi",
    "categoryLabel": "Tooling, Modules & ABI",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4431R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4431r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Relocation Constructor Still Has to Survive Real C++",
    "wireHeadline": "Pablo Halpern's P4431R0 pitches a sixth special member to rescue C++ relocation",
    "summary": "After P2786R13 was pulled from C++26 in Kona via P3920R0, Pablo Halpern's P4431R0 asks EWGI to restart trivial relocation around a general relocation constructor. Although this direction enables `requires` clauses and excludes polymorphic types, the sketch overlooks user-declared destructors, clashes with `constexpr` and `std::byte` lifetimes, and ties library optimizations to a multi-cycle ABI overhaul.",
    "takeaways": [
      "**Two key design wins:** Modeling relocation as a special member function lets templates gate trivial relocatability with ordinary `requires` clauses and excludes polymorphic classes that need vtable pointer fixups on ARM64e.",
      "**Lifetime and destructor traps:** Defaulting relocation while ignoring user-declared destructors silently breaks address-pinned types during `std::vector` growth, and banning `memcpy` contradicts the paper's own `std::byte` type-erasure sketch and `constexpr` goals.",
      "**ABI and ecosystem hurdles:** Extending relocation to function parameters hits the Itanium caller-destroy versus MSVC callee-destroy ABI split while leaving `memcpy` and `realloc` fast paths in Qt, Folly, and Bloomberg libraries unresolved."
    ],
    "artworkCaption": "Pablo Halpern's P4431R0 sets aside C++26's withdrawn class specifiers, wagering that trivial relocation requires a sixth special member function despite steep destructor, `constexpr`, and ABI hurdles.",
    "artwork": "assets/artwork/p4431r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a stone bridge crane hoisting a sixth keystone above a chained crate suspended between uneven CALLER and CALLEE piers beside discarded timber scaffolding."
  },
  {
    "paperId": "P4433R1",
    "mailing": "2026-12",
    "paperTitle": "Do not remove Contracts from C++26",
    "authors": [
      "Timur Doumler",
      "Joshua Berne",
      "Gašper Ažman",
      "Balog Pál",
      "Peter Bindels",
      "Aurélien Cassagnes",
      "Peter Dimov",
      "Steve Downey",
      "Eric Fiselier",
      "Fabio Fracassi",
      "Pablo Halpern",
      "Tom Honermann",
      "Oliver Hunt",
      "John Lakos",
      "Nevin Liber",
      "Lisa Lippincott",
      "Ryan McDougall",
      "Phil Nash",
      "René Ferdinand Rivera Morell",
      "Oliver Rosten",
      "Jan Schultke",
      "Alex Waffl3x",
      "Hui Xie"
    ],
    "authorSlugs": [
      "timur-doumler",
      "joshua-berne",
      "gasper-azman",
      "balog-pal",
      "peter-bindels",
      "aurelien-cassagnes",
      "peter-dimov",
      "steve-downey",
      "eric-fiselier",
      "fabio-fracassi",
      "pablo-halpern",
      "tom-honermann",
      "oliver-hunt",
      "john-lakos",
      "nevin-liber",
      "lisa-lippincott",
      "ryan-mcdougall",
      "phil-nash",
      "rene-ferdinand-rivera-morell",
      "oliver-rosten",
      "jan-schultke",
      "alex-waffl3x",
      "hui-xie"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4433R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4433r1.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Holding the Line on Contracts Past the Ballot Box",
    "wireHeadline": "P4433R1 Rebuts C++26 Contracts Critics as WG21 Patches Draft After Failed Ballot",
    "summary": "Timur Doumler, Joshua Berne, and twenty-two co-authors use P4433R1 to dismantle factual errors in P4334R0 and urge resubmitting C++26 Contracts unchanged after October's failed enquiry ballot. In Búzios, WG21 voted 90 to 41 to keep Contracts, yet added P4451R2's always-enforced labels because sovereign National Bodies govern SC 22 ratification thresholds.",
    "takeaways": [
      "**Forensic P4334R0 Rebuttal:** P4433R1 shows that P2900R14 adds under five thousand net words, P3616R0 deferred virtual-function contracts before Hagenberg, P3878R1 resolved library hardening by barring *observe* in hardened mode, and P4324R0 forks GCC's `pre`, `post`, and `contract_assert` implementation.",
      "**Selective Implementation Evidence:** Mainline support rests on GCC while Clang and EDG implementations live on personal forks, field trials only wrapped `contract_assert` behind existing macros, and P3893R0 warned that the cited CodeQL prototype analyzed `assert` macros rather than P2900 specifiers.",
      "**Sovereign Ballot Reality:** Because SC 22 enquiry ballots enforce formal National Body voting thresholds rather than WG21's internal sustained-opposition rule, Búzios delegates set aside unchanged resubmission and pulled always-enforced labels from C++29 via P4451R2 to answer FR03-052."
    ],
    "artworkCaption": "WG21's 90-to-41 Búzios vote kept Contracts in C++26, yet October's failed 12-to-8 P-member ballot forced a late P4451R2 patch adding always-enforced labels for SC 22 ratification.",
    "artwork": "assets/artwork/p4433r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of engineers pointing past a dismantled scale model as workers bolt a plate onto a bridge truss halted before a locked ratification gatehouse and hourglass."
  },
  {
    "paperId": "P4435R0",
    "mailing": "2026-12",
    "paperTitle": "Modernizing BDE With ContextAwaitable and Boost.Capy",
    "authors": [
      "Vinnie Falco",
      "Mungo Gill"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "mungo-gill"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4435R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4435r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "What Happens When You Link Real BDE to C++20 Coroutines",
    "wireHeadline": "P4435R0 Links Real Bloomberg BDE Packages to C++20 Coroutines via Boost.Capy",
    "summary": "In P4435R0 for the December 2026 post-Búzios mailing, Vinnie Falco and Mungo Gill wire real Bloomberg BDE packages into Boost.Capy's ContextAwaitable C++20 coroutines across four demos. The report gives LEWG compiled evidence for incremental C++17 coexistence, single-pointer arena tasks, and root-downward teardown, while exposing the `<coroutine>` layout and cross-DLL runtime hooks needed for ISO C++.",
    "takeaways": [
      "**PMR Arena Coroutine Tasks:** BDE arenas plug directly into Boost.Capy via `std::pmr::memory_resource` to support single-pointer tasks and root-downward teardown while keeping `std::allocator_arg_t` out of signatures, though cross-thread safety requires the out-of-line thread-local hooks explored in P4506R0 and universal task cooperation across `co_await`.",
      "**Synthetic Handle ABI Seam:** Achieving zero-allocation callback and sender bridges relies on mimicking undocumented GCC, Clang, and MSVC coroutine frame layouts, underscoring why companion paper P4126R2 asks for a compiler-blessed base class in `<coroutine>`.",
      "**Enterprise Toolchain Integration Limits:** Even with a strict C++17 translation unit sharing an intrusive FIFO queue with C++20 coroutines, bridging BDE's copy-only thread pool adds per-job heap allocations and Windows Clang builds had to compile BDE in C++20 mode to match span types."
    ],
    "artworkCaption": "P4435R0 wires real Bloomberg BDE arenas and thread pools directly into C++20 coroutines, trading slide-deck abstraction for working bridges whose zero-overhead path still awaits standardized `<coroutine>` and runtime hooks.",
    "artwork": "assets/artwork/p4435r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a legacy iron pumping engine coupled to a modern turbine manifold supported on provisional shims beside nested vertical shutoff valves inside a vaulted waterworks."
  },
  {
    "paperId": "P4437R0",
    "mailing": "2026-12",
    "paperTitle": "A response to P4419, on P4324 and strict contracts",
    "authors": [
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "ville-voutilainen"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4437R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4437r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Running code beats hand-waving, even when you cite the wrong paper number",
    "wireHeadline": "Voutilainen's P4437R0 Rebuts C++26 Contracts Defense With Working GCC Branch",
    "summary": "In P4437R0, Ville Voutilainen rebuts P4433R0 with a public GCC branch that routes plain contract assertions through `<contracts>` control objects and verifies 478 of 509 hardened libstdc++ preconditions. Submitted to EWG after the failed C++26 enquiry ballot and WG21's 41-to-90 Búzios poll against removing contracts, the branch challenges core-language evaluation claims while exposing header, linking, and soundness trade-offs.",
    "takeaways": [
      "**Library control objects:** P4324 routes plain `pre`, postcondition, and contract assertions through C++ classes in `<contracts>` rather than core-language evaluation, trading P3400's compiler-owned extensibility for header coupling, flipped constification and exception defaults in P4324R1, and cross-translation-unit linking hazards.",
      "**Strict predicates in libstdc++:** Marking 204 functions and templates across 44 headers as conveyor functions lets the GCC branch compiler-verify 478 of 509 hardened assertions, though P4423R1 excludes data races, unbounded recursion, and `std::span` mutations while pushing annotations virally into callers.",
      "**C++26 contracts ballot impasse:** Aiming a misnumbered rebuttal at October's P4433R0 instead of November's P4433R1 muddies the paper trail, leaving WG21 torn between locking a contested core-language evaluation model into ISO/IEC 14882 and waiting on a single-vendor GCC fork still closing soundness loopholes."
    ],
    "artworkCaption": "Voutilainen's GCC branch moves plain assertions into `<contracts>` control objects and verifies 94 percent of hardened libstdc++ checks, trading C++26's fixed core-language engine for header, linking, and analyzer-soundness limits.",
    "artwork": "assets/artwork/p4437r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a municipal waterworks hall where a wheeled prototype rig with a detachable CONTROL manifold and aligned gauges stands beside a sealed CORE vault."
  },
  {
    "paperId": "P4440R0",
    "mailing": "2026-12",
    "paperTitle": "Contractually Undefined Behaviour as a Design Philosophy",
    "authors": [
      "Oliver Rosten"
    ],
    "authorSlugs": [
      "oliver-rosten"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4440R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4440r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Renaming Undefined Behavior Will Not Settle the Contracts Fight",
    "wireHeadline": "Rosten Reframes Narrow-Contract Undefined Behavior in P4440R0 After C++26 DIS Failure",
    "summary": "In P4440R0, Oliver Rosten rebrands narrow-contract undefined behavior as \"Contractually Undefined Behaviour\" to defend P2900R14's ignorable preconditions after the failed October 2026 C++26 DIS ballot. Days later in Búzios, WG21 retained Contracts and hurried P4451R2's always-enforced `<contracts>` label into a second DIS draft, showing the real fight turns on optimizer assumptions, mixed-mode linker hazards, and mid-ballot patching.",
    "takeaways": [
      "**Optimizer Assumptions Persist:** Showing that `std::binary_search` needs ignorable sortedness checks to preserve logarithmic complexity still leaves constant-time bounds checks exposed when compilers treat specification boundaries as assumptions that license dead-code elimination and reordered checks.",
      "**Weak Symbol Roulette:** Compiling the same non-inlined `inline` function across translation units with different contract enforcement modes lets ELF, Mach-O, and Windows linkers silently pick whichever weak definition arrives first.",
      "**Standards Path Dependence:** After voting 41 to 90 against removing Contracts in Búzios, WG21 hurried P4451R2's always-enforced `<contracts>` label into a second DIS draft, locking in syntax and violation-handler ABI seams under acute ballot pressure."
    ],
    "artworkCaption": "Oliver Rosten's P4440R0 redraws undefined behavior as a calm specification boundary on paper while WG21 pours concrete around P2900R14 and `<contracts>` between C++26 DIS ballots.",
    "artwork": "assets/artwork/p4440r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a draftsman drawing a boundary blueprint while workers pour concrete around an iron pipe junction with enforce and ignore labels."
  },
  {
    "paperId": "P4443R0",
    "mailing": "2026-12",
    "paperTitle": "Proposed resolution after DIS 14882 (Ed 8) ballot",
    "authors": [
      "J. Daniel Garcia",
      "Ville Voutilainen",
      "Darius Neațu",
      "John Spicer",
      "Harald Achitz",
      "Jonas Persson"
    ],
    "authorSlugs": [
      "j-daniel-garcia",
      "ville-voutilainen",
      "darius-neatu",
      "john-spicer",
      "harald-achitz",
      "jonas-persson"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4443R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4443r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "P4443R0 Had the Ballot Math Right and Still Lost the Room",
    "wireHeadline": "WG21 Rejects P4443R0 Bid to Strip Contracts After Failed C++26 DIS Ballot",
    "summary": "After the C++26 Draft International Standard failed both ISO approval thresholds, P4443R0 by J. Daniel Garcia, Ville Voutilainen, John Spicer, and co-authors urges stripping Contracts before an eight-week second DIS vote. Plenary in Búzios rejected removal 41 to 90 for rushed P4451R2 contract labels, risking the rest of C++26 on another contested National Body ballot.",
    "takeaways": [
      "**Sovereign Ballot Arithmetic:** With P-member approval at 60% and negative National Body votes at 41%, an unchanged retry stood little chance at SC 22 even if P4443R0 overstated ten countries' eleven removal comments and two ISO Directives rules.",
      "**Revert Scope and Hardening:** Severing Contracts via P4446R0 touches fourteen clauses rather than mere editorial prose, deleting `contract_assert`, `pre`, `post`, and `<contracts>` while rewriting violated hardened library preconditions from handler-backed contract assertions into implementation-defined termination.",
      "**Rushed Búzios Alternative:** With P4443R0 offering only a two-sentence C++29 promise from authors pulling in different design directions, plenary chose a 48-hour P4451R2 scramble that couples enforced headers to `<contracts>` and freezes angle-bracket label syntax ahead of template forwarding and settled violation-handler ABIs."
    ],
    "artworkCaption": "After C++26 failed its October 2026 DIS ballot, WG21 plenary voted 41 to 90 against stripping Contracts under P4443R0 and bet the second ballot on rushed P4451R2 contract labels.",
    "artwork": "assets/artwork/p4443r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway engineer stopped by four delegates from uncoupling a tilted rear car as mechanics shim its frame beside a BALLOT semaphore post."
  },
  {
    "paperId": "P4445R0",
    "mailing": "2026-12",
    "paperTitle": "Feedback on the P4324R0 Redesign of C++26 Contracts",
    "authors": [
      "Joshua Berne"
    ],
    "authorSlugs": [
      "joshua-berne"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4445R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4445r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "What Survives Joshua Berne's Stress Test of P4324R0",
    "wireHeadline": "Joshua Berne's P4445R0 Audit Challenges P4324R0 Contracts Redesign on Build Control",
    "summary": "In P4445R0, Joshua Berne audits Ville Voutilainen's P4324R0 contract control objects and five companion proposals, showing how encoding evaluation policies in header types shifts control from binary builders to library authors. At Búzios, WG21 voted 90 to 41 to keep Contracts in C++26 for a revised eight-week ballot while P4520R0 closed 35 of 36 GCC prototype bugs.",
    "takeaways": [
      "**Build control and ODR:** Baking evaluation rules into P4324R0 control types hands assertion policy to header authors rather than binary builders, while flag-dependent compile-time queries flip declaration validity and virtual overrides across translation units.",
      "**Companion prototype hazards:** Testing the companion proposals exposed viral `std::vector` liveness annotations alongside missed dangling references in P4423R0, per-library hash tables and link-order sensitivity in P4425R0, and dropped indirect checks in P4426R0.",
      "**Symmetry and ballot scrutiny:** While P4520R0 fixed 35 of 36 prototype bugs within six weeks, Berne measured P4324R0 against six experimental C++29 extensions of his own, underscoring why the patched C++26 draft faces skeptical National Body scrutiny."
    ],
    "artworkCaption": "Competing experimental compiler forks collide over who governs `pre` assertions in multi-library builds, as WG21 patches `<contracts>` and the C++26 draft in Búzios ahead of a revised enquiry ballot.",
    "artwork": "assets/artwork/p4445r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of an inspector stress-testing a leaking prototype valve beside a fragmented BUILD pipe manifold while mechanics patch a DRAFT conduit beneath watching surveyors."
  },
  {
    "paperId": "P4446R0",
    "mailing": "2026-12",
    "paperTitle": "Wording for removal of the C++26 Contracts feature",
    "authors": [
      "J. Daniel Garcia",
      "Ville Voutilainen",
      "Darius Neațu"
    ],
    "authorSlugs": [
      "j-daniel-garcia",
      "ville-voutilainen",
      "darius-neatu"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4446R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4446r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Cutting Contracts Out of C++26 Is Easy Until You Hit Hardening",
    "wireHeadline": "P4446R0 Drafts Full C++26 Contracts Removal Wording While Leaving Hardening Gaps",
    "summary": "Written by J. Daniel Garcia, Ville Voutilainen, and Darius Neațu after the first C++26 enquiry draft failed, P4446R0 supplies the normative diff to remove Contracts from C++26. WG21 rejected removal twice in Búzios and patched Contracts via P4451R2 for a second ballot, while P4446R0 shows removal cuts cleanly once Standard Library Hardening retains its `constexpr`, optimizer, and violation-handler rules.",
    "takeaways": [
      "**Clean Core Separation:** Cross-checked against Arthur O'Dwyer's independent revert diff of roughly 1,700 deleted and 50 added lines, P4446R0 removes `pre`, `post`, `contract_assert`, and `<contracts>` while leaving static reflection, senders and receivers, linear algebra, and SIMD intact.",
      "**Hardening Wording Gaps:** Rewriting P3471R4 hardened preconditions to unconditional implementation-defined termination drops `constexpr` compile-time rejection, observable-checkpoint barriers against hoisting undefined behavior across bounds checks, and the replaceable violation handler preserved in P3878R1.",
      "**Enquiry Ballot Stakes:** After Version 1 drew nearly 41 percent negative votes and Búzios plenary rejected removal 56 to 92 and 41 to 90, P4446R0 gives WG21 a 95-percent-complete contingency if Version 2 misses ISO's ballot thresholds under the three-year cancellation clock."
    ],
    "artworkCaption": "P4446R0 cleanly unhooks Contracts from the C++26 core language, exposing how Standard Library Hardening quietly relies on contract wording for `constexpr` checks, optimizer barriers, and violation handlers.",
    "artwork": "assets/artwork/p4446r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a chain hoist lifting a CONTRACTS cylinder off an industrial manifold while taut linkage rods stay attached to an adjacent riveted HARDENING dome."
  },
  {
    "paperId": "P4447R0",
    "mailing": "2026-12",
    "paperTitle": "Errno-less math",
    "authors": [
      "Jan Schultke",
      "Matt Borland"
    ],
    "authorSlugs": [
      "jan-schultke",
      "matt-borland"
    ],
    "groups": [
      "SG6"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "numerics-and-performance",
    "categoryLabel": "Numerics & Performance",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4447R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4447r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Banishing Math Errno Costs More Than a Compiler Flag",
    "wireHeadline": "P4447R0 Math errno Ban Would Force Duplicate C Math Libraries on Linux and Windows",
    "summary": "Submitted to SG6 in the December 2026 post-Búzios mailing, Jan Schultke and Matt Borland's P4447R0 lets hosted targets zero `math_errhandling`, adds a `<cmath>` mode that leaves `errno` untouched, and bars `std::simd` math from writing `errno`. Because glibc and Windows UCRT set `errno`, conformance demands duplicate math libraries, risks mixed-build One Definition Rule violations, and splits C++ from ISO C23.",
    "takeaways": [
      "**Duplicate Math Libraries:** Banning `errno` writes across `<cmath>` and unconditionally in `std::simd` goes far beyond eliding inline checks, forcing Linux glibc and Windows UCRT toolchains to ship and maintain a second complete math runtime.",
      "**Binary Boundary Hazards:** Linking objects compiled under different `errno` modes causes inline code that inspects `math_errhandling` to violate the One Definition Rule, while bundling a separate C++ math engine risks last-bit numerical drift against host C calls.",
      "**Uncoordinated C23 Divergence:** Letting hosted WebAssembly targets set `math_errhandling` to zero brings real relief, yet redefining a shared C header macro solely in SG6 splits C++ from ISO C23 while leaving compile-time `<cmath>` evaluation deferred."
    ],
    "artworkCaption": "Collapsing `errno` guard branches into a single vector square-root instruction looks effortless, until turning a compiler switch into a `<cmath>` guarantee requires shipping a second complete math library.",
    "artwork": "assets/artwork/p4447r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a hand flipping a bypass toggle on a valve manifold while a crane lowers a duplicate cast-iron pumping engine beside mismatched seam gauges."
  },
  {
    "paperId": "P4449R0",
    "mailing": "2026-12",
    "paperTitle": "Refining the preprocessing directive recognition rules for module ;",
    "authors": [
      "Yihan Wang"
    ],
    "authorSlugs": [
      "yihan-wang"
    ],
    "groups": [
      "SG2",
      "SG15",
      "EWG",
      "CWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "tooling-modules-and-abi",
    "categoryLabel": "Tooling, Modules & ABI",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4449R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4449r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Narrow Preprocessor Fix for `module` That Almost Matches Its Prototype",
    "wireHeadline": "P4449R0 Restricts Preprocessor module; Directive Rule to Restore C++17 Compatibility",
    "summary": "Addressed to SG2, SG15, EWG, and CWG, Yihan Wang's P4449R0 treats bare `module;` as a directive only when `module` is the first token after initial `#line` directives, repairing C++17 code broken by P1857R3. The rule preserves lexical dependency scanning while leaving CWG four prototype-versus-wording mismatches and C++20 defect-report status to settle.",
    "takeaways": [
      "**Lexical Scanner Compatibility:** Tracking whether any prior token beyond initial `#line` directives has appeared takes a single bit of prefix state, keeping SG15 dependency scanners purely lexical while restoring C++17 code and macro invocations where `module;` starts a line.",
      "**Named Module Diagnostics:** Keeping `module` followed by an identifier recognized as a directive under CWG 2927 preserves clear compiler errors when programmers forget `module;` above headers before a named module declaration, though P4449R0 should state that trade-off explicitly.",
      "**Four Wording Mismatches:** Before advancing P4449R0 as a C++20 defect report, CWG must align its N5008-based text with a contradictory directive example and with Wang's Clang patch on leading `export`, `#pragma` and line-marker handling, and translation-unit state."
    ],
    "artworkCaption": "P4449R0 narrows bare `module;` recognition to a single bit of lexical prefix state, rescuing auto-formatted C++17 code while leaving CWG four wording mismatches to tighten.",
    "artwork": "assets/artwork/p4449r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a letterpress composing galley narrowed by a top latch labeled FIRST beside a DRAFT diagram, dividers, loupe, and cutaway metal prototype."
  },
  {
    "paperId": "P4451R2",
    "mailing": "2026-12",
    "paperTitle": "Early Adoption of an Always-Enforced Label",
    "authors": [
      "Joshua Berne"
    ],
    "authorSlugs": [
      "joshua-berne"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4451R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4451r2.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "The Feature Adopted Over Its Own Author's Objection",
    "wireHeadline": "WG21 Votes P4451R2 Always-Enforced Contracts Label Into Second C++26 DIS",
    "summary": "Joshua Berne's P4451R2 pulls the `<contracts>` specifier `std::contracts::controls::enforced` forward from P3400R5 so runtime `pre`, `post`, and `contract_assert` checks must use a terminating semantic. WG21 rushed the slice into the second C++26 Draft International Standard in Búzios after October's ballot failed, accepting unresolved cross-library ABI hazards over Berne's own objection to keep Contracts in C++26.",
    "takeaways": [
      "**Shared library ABI hazard:** Attaching `std::contracts::controls::enforced` to a `pre` check lets optimizing compilers delete defensive branches in callers, risking undefined behavior when a shared library later relaxes that precondition while P4451R2 leaves normative remedies to C++29.",
      "**Syntax and header coupling:** Choosing the P3400R5 angle-bracket slot avoids the negation-typo traps of exclamation-mark proposals like P3911R2 and P4044R0, though ordinary C++ name lookup forces every declaring header to pull in `<contracts>` or the standard module.",
      "**Rushed wording and toolchains:** WG21 merged P4451R2 in two days with a feature-test macro collision against C++29 virtual-function contracts, a synopsis mismatch on inline namespaces, and prototype support limited to experimental flags on unreleased compiler branches."
    ],
    "artworkCaption": "After October's failed ballot, WG21 bolted P3400R5's `std::contracts::controls::enforced` slice onto C++26 Contracts in forty-eight hours over author Joshua Berne's own warning against adopting P4451R2.",
    "artwork": "assets/artwork/p4451r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of mechanics bolting an unfinished valve onto a leaking waterworks main beside an ignored warning tag while a worker removes a deferred relief valve."
  },
  {
    "paperId": "P4452R0",
    "mailing": "2026-12",
    "paperTitle": "Correspondence between offsets and pointers to member",
    "authors": [
      "Viacheslav Luchkin",
      "Gašper Ažman"
    ],
    "authorSlugs": [
      "viacheslav-luchkin",
      "gasper-azman"
    ],
    "groups": [
      "SG7",
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "reflection-and-compile-time",
    "categoryLabel": "Reflection & Compile-Time",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4452R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4452r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Extending offsetof Without Breaking Null Member Pointers",
    "wireHeadline": "P4452R0 Expands offsetof and Offset Converters but Threatens Member Null Checks",
    "summary": "In the December 2026 post-Búzios mailing for SG7 and EWG, Viacheslav Luchkin and Gašper Ažman's P4452R0 lifts the standard-layout restriction on `offsetof` and adds `constexpr` functions converting between data-member pointers and `ptrdiff_t` offsets. To accommodate an Itanium ABI cast collision, however, its draft wording leaves null comparisons and `bool` conversions unspecified for every non-null data-member pointer.",
    "takeaways": [
      "**Overbroad null-pointer rule:** Addressing an Itanium ABI derived-to-base cast that produces a negative-one offset, the draft makes null comparisons and `bool` conversions unspecified for every non-null data-member pointer while overlooking Microsoft ABI representations that span four, eight, or twelve bytes.",
      "**Inherited offset macro gaps:** Lifting the standard-layout limit on `offsetof` fixes a real trap where P2996R13 reflection reports base-relative offsets for inherited members, yet delegating to ISO C's static-object rule collides with abstract classes and reference members.",
      "**Leaky reverse offset converter:** Excluding derived-class and virtual-base fields breaks round-tripping for the reverse converter, while its draft precondition lets runtime offsets forge pointers to private members, blocks const-qualification conversions, and parks the helpers provisionally in `<memory>` rather than `<cstddef>`."
    ],
    "artworkCaption": "Widening `offsetof` beyond standard-layout classes closes a real C++26 gap, yet P4452R0 answers a negative-one Itanium ABI collision by sacrificing reliable `bool` checks on every data-member pointer.",
    "artwork": "assets/artwork/p4452r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of an open steel caliper measuring a stepped block to a negative-one null notch while a heavy iron sledgehammer shatters ordinary dial inspection gauges."
  },
  {
    "paperId": "P4453R1",
    "mailing": "2026-12",
    "paperTitle": "Memory allocation with senders/receivers; a response to IE-133",
    "authors": [
      "Dietmar Kühl",
      "Lucian Radu Teodorescu"
    ],
    "authorSlugs": [
      "dietmar-kuhl",
      "lucian-radu-teodorescu"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4453R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4453r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Forty-Eight Hours to Patch a C++26 Allocator Bug",
    "wireHeadline": "WG21 Adopts P4453R1 Scheduler Allocator Query for C++26 to Answer Irish Comment IE-133",
    "summary": "Dietmar Kühl and Lucian Radu Teodorescu's P4453R1 answers Ireland's IE-133 comment on `<execution>` allocation, adding a task scheduler-allocator query while preserving the parallel scheduler's replaceable backend boundary. Adopted for C++26 at Búzios after a 48-hour pivot and an editorial repair, it pairs sound parallel-scheduler engineering with a rushed task fix that still reaches `std::allocator` under `sync_wait`.",
    "takeaways": [
      "**Task Allocator Snags:** Even after Sunday's N5071 synopsis repair, coroutine tasks still instantiate `std::allocator` under `sync_wait`, trigger `std::terminate` when an exhausted pool throws during `noexcept` startup, and downgrade nested tasks to the general environment allocator.",
      "**Parallel Scheduler Boundary:** Keeping polymorphic allocator queries off the virtual frontend-backend seam protects desktop and server performance while letting embedded targets replace the backend outright, leaving only the unspecified inline scratch-buffer size as a portability trade-off.",
      "**Rushed Ballot Triage:** Three coroutine task allocator redesigns across P3552R3, P3980R1, and P4453R1's 48-hour Búzios rewrite underscore WG21's own N5069 warning against freezing a freshly invented `<execution>` interface into ISO/IEC 14882 under ballot deadline pressure."
    ],
    "artworkCaption": "At Búzios, P4453R1 held the line on the parallel scheduler's replaceable backend seam while introducing a 48-hour `<execution>` query rewrite that still leaves coroutine tasks exposed to `std::allocator` fallbacks.",
    "artwork": "assets/artwork/p4453r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a vaulted municipal waterworks hall contrasting a leaking patched pipe manifold draining into a DEFAULT grate against a cleanly sealed BOUNDARY bulkhead flange."
  },
  {
    "paperId": "P4454R0",
    "mailing": "2026-12",
    "paperTitle": "When a language's creator and its steward body strongly disagree",
    "authors": [
      "Herb Sutter"
    ],
    "authorSlugs": [
      "herb-sutter"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4454R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4454r0.pdf",
    "publishedAt": "2026-12-18",
    "model": "gemini-4-neon-1m-high",
    "headline": "Blaming the Creator Misses Why National Bodies Rejected C++26",
    "wireHeadline": "Sutter Attributes C++26 Ballot Defeat to Stroustrup Split as Nations Cite Contract Risks",
    "summary": "In P4454R0, Herb Sutter attributes SC 22's rejection of the first C++26 draft primarily to Bjarne Stroustrup's opposition to P2900R14 contracts and floats exit paths outside ISO. After Búzios voted 41 to 90 against removing contracts and bolted on P4451R2's `<contracts>` labels, December's second ballot tests whether a forty-eight-hour patch resolves ten countries' toolchain and deployment objections.",
    "takeaways": [
      "**Multi-Vendor Contract Gaps:** Ten countries asked to pull P2900R14 contracts as SC 22 rejected the draft 12 to 8, citing a lone experimental compiler, sustained Microsoft and EDG objections, unresolved mixed-translation-unit inline behavior, and ignorable `pre` checks.",
      "**Unworkable ISO Exit Ramps:** Sutter's contingency ideas for bypassing SC 22 collide with ISO's copyright over rejected drafts and would trade ISO/IEC 14882's sovereign national votes and World Trade Organization procurement standing for corporate-dues voting in INCITS.",
      "**Costly Búzios Label Patch:** Rather than removing contracts, WG21's forty-eight-hour P4451R2 compromise leaves plain `pre` assertions ignorable, requires headers seeking enforced checks to include `<contracts>`, blocks dependent policy expressions in generic templates, and forced a feature-test macro fix."
    ],
    "artworkCaption": "WG21's 114-to-12 Croydon consensus meets SC 22's 12-to-8 sovereign ballot rejection, testing whether P4451R2's forty-eight-hour `<contracts>` patch can rescue C++26 in December's second enquiry vote.",
    "artwork": "assets/artwork/p4454r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of engineers bolting a clasp onto an unsewn ledger behind ten ballot weights while a robed elder opens an EXIT door under a CHARTER arch."
  },
  {
    "paperId": "P4455R0",
    "mailing": "2026-12",
    "paperTitle": "Subsetting as a full feature",
    "authors": [
      "Peter Bindels"
    ],
    "authorSlugs": [
      "peter-bindels"
    ],
    "groups": [
      "SG23"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4455R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4455r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Three Days of GCC Code Exposed What Standalone Subsetting Still Misses",
    "wireHeadline": "P4455R0 Pitches Standalone C++ Subsetting Attributes as GCC Trial Hits Header Traps",
    "summary": "Expanding P3716R1 for SG23 ahead of the stalled P3589R3 Profiles framework, Peter Bindels's P4455R0 proposes four standalone subsetting attributes backed by a three-day GCC prototype. Compile-time rejection preserves ABI compatibility for accepted code, yet active rules flow into `<vector>`, templates, C++20 modules, and concept probes, exposing the boundary traps blocking standalone subsetting.",
    "takeaways": [
      "**GCC prototype findings:** Testing subsetting in GCC showed that pure compile-time rejection preserves ABI compatibility for accepted code, while banning C-style variadics immediately broke POSIX calls like open and ioctl and banning integer promotions drowned ordinary code in diagnostics.",
      "**Library boundary traps:** File-scope subset activation bleeds straight into `<vector>` and POSIX headers, leaves template instantiation and C++20 module rules unsettled, and forces unevaluated concept probes into a choice between hard errors and silent overload changes.",
      "**Tooling and audit standards:** Existing static analyzers and clang-tidy checks already enforce `std::println` over `printf` and `std::cout` and confine `reinterpret_cast` to narrow wrappers using system-header filters, while MISRA C++ and DO-178C assessors require documented suppression justifications rather than P4455R0's bare attribute."
    ],
    "artworkCaption": "Wiring standalone subset attributes into GCC took three days, yet leaving a small demo for `<vector>`, templates, and POSIX headers revives every boundary problem behind Profiles.",
    "artwork": "assets/artwork/p4455r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a bolted iron SUBSET sluice gate in a vaulted waterworks whose rod and surging flow breach a HEADERS arch into heavy pipes and valves."
  },
  {
    "paperId": "P4456R0",
    "mailing": "2026-12",
    "paperTitle": "Revisiting attribute placement on Contracts",
    "authors": [
      "Jan Schultke"
    ],
    "authorSlugs": [
      "jan-schultke"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4456R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4456r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Moving Contract Attributes for C Was Already Too Late by Búzios",
    "wireHeadline": "P4456R0 Rebuts French C Liaison Claim as Búzios Keeps C++26 Contract Attributes Put",
    "summary": "Jan Schultke's P4456R0 answers French ballot comment FR02-077, refuting its claimed SG22 liaison deal while weighing status-quo, suffix, and removal options for `pre` and `post` contract attributes. At Búzios, WG21 left attributes in place and adopted P4451R2's control labels into C++26 DIS Version 2, ending C macro compatibility and locking label-before-attribute syntax into the ballot draft.",
    "takeaways": [
      "**C liaison reality:** Jens Gustedt's C proposal matched C++26 attribute placement in WG14 N3789 until dropping attributes after Croydon in WG14 N3867, while unapproved WG14 N3929 binds trailing attributes to the function declarator and defines a `<stdc_contract.h>` `post` macro that breaks C++ callers like Boost.Asio.",
      "**Attribute placement trade-offs:** Keeping P2900R14's slot right after `pre` and `post` preserves GCC's trailing function-attribute extension and stops stripped conditional macros from silently migrating suffix attributes onto function declarations, whereas Búzios's adoption of P4451R2 places angle-bracketed control labels ahead of attributes right away in C++26.",
      "**Pre-Búzios wording bugs:** Written ten days before Búzios, P4456R0 drops the trailing `contract_assert` semicolon in both wording diffs, mangles an alias-declaration ambiguity example, and drafts its suffix `__cpp_contracts` bump against the post-Brno C++29 working draft N5054 instead of the C++26 DIS."
    ],
    "artworkCaption": "While P4456R0 weighed moving contract attributes for C, WG21 at Búzios placed P4451R2's control labels between `pre` and the condition ahead of any attribute, ending the C macro bridge before ballot.",
    "artwork": "assets/artwork/p4456r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of masons bolting a LABEL keystone beside an ATTR medallion on a stone arch, with a severed footbridge and a sealed BALLOT plan."
  },
  {
    "paperId": "P4459R0",
    "mailing": "2026-12",
    "paperTitle": "std::widening_mul",
    "authors": [
      "Jan Schultke"
    ],
    "authorSlugs": [
      "jan-schultke"
    ],
    "groups": [
      "SG6"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "numerics-and-performance",
    "categoryLabel": "Numerics & Performance",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4459R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4459r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Widening Multiplication Needs One Result Type, Not Two",
    "wireHeadline": "P4459R0 Routes Widening Multiplication Through Adopted C++29 Wide Result Type",
    "summary": "Jan Schultke's P4459R0 extends `std::wide_result` to signed integers and proposes splitting `std::widening_mul` out of Tiago Freire's P3161R6 so `<numeric>` standardizes a single double-width result type. Dated ten days before Búzios adopted P3642R8 into the C++29 working draft, the SG6-routed R0 needs coordination with Freire, explicit rationale for its unsigned low half, freestanding fixes, and a wording rebase.",
    "takeaways": [
      "**Unsigned low word:** Pairing a signed high half with an unsigned low half reverses P3161R6 so lexicographical `operator<=>` orders signed two's-complement products accurately, a change R0 introduces only in its member typedefs.",
      "**Wording and ABI snags:** Written against P3642R7, the draft misses P3642R8's defaulted `operator<=>`, where placing the low word first for little-endian layout or x86-64 System V registers can invert comparisons, alongside synopsis gaps in `constexpr` and freestanding support.",
      "**Splitting P3161R6 cleanly:** Moving `std::widening_mul` to an accessor-based `std::wide_result` leaves P3161R6's other `<numeric>` operations returning structured-binding aggregates, and R1 still needs sign-off from Tiago Freire as SG6 and LEWG align review."
    ],
    "artworkCaption": "Unifying `std::widening_mul` under C++29's `std::wide_result` gives `<numeric>` a single double-width product type while confining the sign bit to the high word so `operator<=>` orders signed products accurately.",
    "artwork": "assets/artwork/p4459r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of an assayer measuring stacked weights with a signed upper cylinder beside a unified casing, an empty tray, and a balance marked HIGH and LOW."
  },
  {
    "paperId": "P4460R0",
    "mailing": "2026-12",
    "paperTitle": "UTF Transcoding View INput",
    "authors": [
      "Eddie Nolan"
    ],
    "authorSlugs": [
      "eddie-nolan"
    ],
    "groups": [
      "SG16",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "unicode-and-text",
    "categoryLabel": "Unicode & Text",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4460R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4460r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Dropping the Casting Tax on C++29 UTF Transcoding",
    "wireHeadline": "P4460R0 Asks SG16 and LEWG to Let C++29 UTF Views Accept Narrow and Wide Strings",
    "summary": "Eddie Nolan's P4460R0 proposes amending P2728R17 so C++29 UTF transcoding views accept `char` and `wchar_t` directly under renamed adaptors like `utf_to_utf32` rather than forcing `as_char8_t` casts. Heading to SG16 and LEWG to revisit SG16's 2023 type-purity poll, the diff balances range ergonomics against non-UTF narrow encodings while needing wording fixes before LWG.",
    "takeaways": [
      "**Cleaner range composition:** Folding `char` and `wchar_t` into `utf_to_utf32` removes custom dispatch helpers, returns base iterators into the caller's string rather than an `as_char8_t` wrapper, and states the UTF precondition in the adaptor name.",
      "**Platform portability traps:** Gating concepts on literal-encoding flags would risk one-definition-rule mismatches across translation units, while extending the UTF-32 fast path makes `wchar_t` views random-access and sized on Linux and macOS yet bidirectional and unsized on Windows.",
      "**Three wording defects:** Before LWG review, the P2728R17 diff must classify malformed `char` and 16-bit `wchar_t` inputs by their UTF encoding rather than the UTF-32 fallback, move the `wchar_t` width check into the input concept, and constrain `char` to 8-bit targets."
    ],
    "artworkCaption": "P4460R0 revisits SG16's 2023 type fence by moving the UTF precondition from `as_char8_t` boilerplate into `utf_to_utf32`, letting `char` and `wchar_t` strings enter C++29 transcoding views directly.",
    "artwork": "assets/artwork/p4460r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of narrow and wide pipes entering an open waterworks gate marked UTF past a discarded adapter while an engineer measures width above a FAULT basin."
  },
  {
    "paperId": "P4461R1",
    "mailing": "2026-12",
    "paperTitle": "The discombobulation of extensible math functions",
    "authors": [
      "Jan Schultke"
    ],
    "authorSlugs": [
      "jan-schultke"
    ],
    "groups": [
      "SG6"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "numerics-and-performance",
    "categoryLabel": "Numerics & Performance",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4461R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4461r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Two Short Sentences Cannot Specify a Square Root",
    "wireHeadline": "P4461R1 Presses SG6 to Define Real Numerical Contracts for C++ Extensible Math Functions",
    "summary": "In SG6's December 2026 post-Búzios mailing, Jan Schultke's P4461R1 evaluates P4188R1 across sixteen floating-point criteria, showing its two-sentence `std::math::sqrt` contract leaves custom types unspecified beyond the bare result while tying built-in floats to `std::sqrt` and `errno`. Before adopting thirty-eight customization points, SG6 must choose between loose algebraic dispatch and real numerical contracts coordinated with WG14.",
    "takeaways": [
      "**Unspecified Custom Semantics:** P4188R1 leaves rounding, subnormals, NaN handling, and derived properties like non-negativity and a fixed point at one unspecified for user-defined types, risking division by zero, drift, or crashes in routine code like quaternion normalization.",
      "**Costly Legacy Delegation:** Routing built-in floating-point types through `std::sqrt` drags `<cmath>` and `errno` guards into the new namespace, turning a single hardware instruction into a branch and library call while dodging the trade-off between strict ISO/IEC 60559 rounding and `-ffast-math` speed.",
      "**Committee Capacity Limits:** Because WG14's larger floating-point group drove C23's math functions and Annexes F and H, SG6 must either scope the new namespace as loose algebraic dispatch for units and linear algebra or define rigorous contracts in lockstep with WG14."
    ],
    "artworkCaption": "Two short sentences can dispatch `std::math::sqrt` across custom types, yet sixteen low-level floating-point details stand between a tidy customization point and a square root callers can trust.",
    "artwork": "assets/artwork/p4461r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of an inspector magnifying a contract plaque on a hollow waterworks manifold labeled unspecified, beside a legacy trap and an engineer halting the valve."
  },
  {
    "paperId": "P4463R0",
    "mailing": "2026-12",
    "paperTitle": "enable_view shouldn't be ignored",
    "authors": [
      "Tomasz Kamiński"
    ],
    "authorSlugs": [
      "tomasz-kaminski"
    ],
    "groups": [
      "SG9",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4463R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4463r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "When Opting Into a C++ View Silently Hands Back a Dangling Reference",
    "wireHeadline": "P4463R0 Targets C++26 Dangling Reference Trap in Non-Movable Range Views",
    "summary": "In P4463R0, paired with LWG 4639 for SG9 and LEWG review after Búzios, Tomasz Kamiński updates `viewable_range` to check `enable_view` so non-movable C++26 `std::optional` lvalues stop silently borrowing via `ref_view` and dangling. Reviewers must still align `views::all` wording so libc++ matches libstdc++ and MSVC STL, while weighing C++20 and C++23 backport breakage.",
    "takeaways": [
      "**Dangling Optional Pipelines:** Because P3168R2 unconditionally enabled `enable_view` for `std::optional` in C++26, optionals holding map entries or immutable values fail movability, reject rvalue adaptors, and silently wrap local lvalues in a dangling `ref_view`.",
      "**Toolchain Wording Gap:** Prototyping the `viewable_range` fix in libstdc++ caught a broken UTF transcoding view in GCC, yet the three-branch specification for `views::all` still lets LLVM's libc++ accept and dangle on direct `views::all` calls that libstdc++ and MSVC STL reject.",
      "**Backports and Optional Assignment:** Backporting P4463R0 as a C++20 and C++23 Defect Report breaks incomplete custom views while forcing awkward `ref_view` branches onto scoped helpers, and teaching `std::optional` destroy-and-emplace assignment in C++29 offers a cleaner follow-up than P4346R1's separate wrapper."
    ],
    "artworkCaption": "Checking `enable_view` in `viewable_range` turns C++26's silent `ref_view` dangling trap into a compile-time error, once `views::all` aligns libc++ with libstdc++ and MSVC STL.",
    "artwork": "assets/artwork/p4463r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway yard where an EXPRESS car dangles a broken chain on a BYPASS siding beside three parallel switch tracks."
  },
  {
    "paperId": "P4464R0",
    "mailing": "2026-12",
    "paperTitle": "This is a brief follow-up to Herb Sutter's P4454",
    "authors": [
      "Bjarne Stroustrup"
    ],
    "authorSlugs": [
      "bjarne-stroustrup"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4464R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4464r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Bjarne Stroustrup Refuses to Play the Lone Veto in P4464R0",
    "wireHeadline": "Stroustrup Rebuts Sutter in P4464R0, Backing ISO Votes on C++26 Contracts",
    "summary": "In P4464R0, Bjarne Stroustrup rebuts Herb Sutter's P4454R0 claim of a founder's veto, defending National Body objections to P2900 contracts and urging deferral to C++29. One week later in Búzios, WG21 kept P2900 with P4451R2's `enforced` label, sending C++26 to a second ISO enquiry ballot over technical readiness and sovereign governance.",
    "takeaways": [
      "**Toolchain and ABI Risks:** GCC's P2900 implementation remains experimental, mixed-flag builds leave inline functions and templates with fragile checking, and virtual-function contracts plus postcondition value captures wait until C++29 even as C++26 locks grammar and ABI assumptions into ISO/IEC 14882.",
      "**Sovereign Ballot Safeguards:** ISO enquiry rules count negative country votes only with written technical comments, backing P4464R0's case that National Bodies acted as an independent safety valve alongside multi-author critiques in P3573R0 and P4334R0.",
      "**Búzios Off-Ramp Rejected:** As recorded in N5069, WG21 voted 56 to 92 and 41 to 90 against removing P2900 from C++26, adding P4451R2's `enforced` label instead for an eight-week second ballot requiring two-thirds approval from voting SC 22 members and at most one-quarter negative country votes."
    ],
    "artworkCaption": "Bjarne Stroustrup steps off Sutter's pedestal in P4464R0, insisting National Bodies judged P2900 contracts on engineering readiness before WG21 staked C++26 on `enforced` and a second ISO ballot.",
    "artwork": "assets/artwork/p4464r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of an engineer descending a VETO turret to join inspectors reviewing ledgers while workers push an unfinished truss past a DEFER switch toward a BALLOT gate."
  },
  {
    "paperId": "P4465R0",
    "mailing": "2026-12",
    "paperTitle": "The DIS Failed - Now what?",
    "authors": [
      "Bjarne Stroustrup"
    ],
    "authorSlugs": [
      "bjarne-stroustrup"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4465R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4465r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Stroustrup Got the C++26 Exit Right and the C++29 Blueprint Backwards",
    "wireHeadline": "Stroustrup Calls for Dropping P2900 Contracts From C++26 After Failed DIS Ballot",
    "summary": "In P4465R0, Bjarne Stroustrup urges WG21 to pull P2900 Contracts from C++26 after the failed October enquiry ballot and start over for C++29. WG21 rejected removal twice in Búzios, adopting P4451R2 on `pre` and `contract_assert` for a second eight-week ballot that tests National Body consensus even as his C++29 sketch understates function-pointer ABI limits.",
    "takeaways": [
      "**ISO ballot arithmetic:** After the October enquiry draft failed 12 to 8 among SC 22 participating members, 2026 ISO/IEC Directives required a fresh eight-week enquiry vote or stage step-back rather than a direct final draft, a rule Stroustrup himself acknowledged three days later in P4476R0.",
      "**Function pointer ABI:** Stroustrup's six-point C++29 sketch expands scope beyond P2900 by demanding contract coverage for raw function pointers, whose fixed single-address C ABI forces a choice among breaking binary interfaces, synthesizing runtime trampolines, or restricting checks to local call sites.",
      "**Post-ballot patch limits:** Adopting P4451R2 in a single week freezes new angle-bracket grammar and ordinary name lookup onto `pre` and `contract_assert` while leaving mixed-flag inline and cross-library concerns open, even as GCC and Clang already ship hardened standard library checks with existing mechanisms."
    ],
    "artworkCaption": "Stroustrup's P4465R0 urged pulling P2900 Contracts off the C++26 train, yet WG21 voted 56 to 92 and 41 to 90 in Búzios to gamble a second ballot on P4451R2.",
    "artwork": "assets/artwork/p4465r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a senior railwayman uncoupling a contested car from Train 26 while mechanics bolt patches beside a failed tally board and oversized 29 blueprint."
  },
  {
    "paperId": "P4466R2",
    "mailing": "2026-12",
    "paperTitle": "Selectively transparent using-declarators (response to FI-067)",
    "authors": [
      "Daniel Katz",
      "Tomasz Kamiński"
    ],
    "authorSlugs": [
      "daniel-katz",
      "tomasz-kaminski"
    ],
    "groups": [
      "EWG",
      "CWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "tooling-modules-and-abi",
    "categoryLabel": "Tooling, Modules & ABI",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4466R2/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4466r2.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "When `import std;` Broke Reflection, and Two Engineers Fixed It Without Wrecking C++29",
    "wireHeadline": "WG21 Adopts P4466R2 to Fix C++26 Reflection Across Standard Library Modules",
    "summary": "Adopted at Búzios for C++26 to resolve FI-067, P4466R2 by Dan Katz and Tomasz Kamiński lets `^^` look through namespace-scope `using` re-exports from the same, inline, or unnamed namespaces. That repairs Reflection with `import std;` and prevents ODR mismatches across mixed `#include` and module builds while keeping C++29 open for Entity Proxies.",
    "takeaways": [
      "**Module Export Plumbing:** Because libstdc++, libc++, and MSVC STL implement `import std;` through namespace-scope `using` declarations that often bridge internal inline ABI namespaces, C++26's blanket ban on reflecting `using` declarations broke `^^` on templates like `std::basic_string` in GCC 16.",
      "**Mixed-Build ODR Safety:** Because C++ permits compilers to translate standard `#include` directives into `import std;`, resolving transparent re-exports to the underlying declaration ensures textual and modular translation units agree on `^^` results across shared inline functions instead of manufacturing ODR violations.",
      "**Disciplined C++29 Boundary:** Leaving cross-namespace aliases, derived-class `using` declarations, and unscoped enumerators ill-formed preserves C++29's Entity Proxy design space while keeping the C++26 rule narrow enough to land in upstream GCC trunk right after Búzios."
    ],
    "artworkCaption": "Adopted at Búzios in response to FI-067, P4466R2 lets C++26's `^^` operator look straight through transparent `using` plumbing in `import std;` while reserving general Entity Proxies for C++29.",
    "artwork": "assets/artwork/p4466r2-artwork.jpg",
    "artworkAlt": "Graphite illustration of two optical sighting tubes labeled INCLUDE and IMPORT aligning through a clear mounted glass lens onto one mechanical core beside a closed C++29 vault."
  },
  {
    "paperId": "P4470R1",
    "mailing": "2026-12",
    "paperTitle": "A dedicated header for execution policies",
    "authors": [
      "Ruslan Arutyunyan"
    ],
    "authorSlugs": [
      "ruslan-arutyunyan"
    ],
    "groups": [
      "LEWG",
      "LWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4470R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4470r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Rescuing parallel algorithms from the C++26 execution header",
    "wireHeadline": "LEWG Clears P4470R1 to Split C++17 Execution Policies Into Dedicated C++29 Header",
    "summary": "Ruslan Arutyunyan's P4470R1 carves C++17's execution policies into a dedicated `<execution_policy>` header so parallel-algorithm callers avoid compiling C++26's senders and receivers framework from P2300R10. Forwarded by LEWG to LWG at Búzios for C++29 with `<execution>` still including the new header, the proposal awaits LWG wording fixes for freestanding `std::is_execution_policy`, stale cross-references, and feature-test macros.",
    "takeaways": [
      "**Protecting serial header builds:** Keeping execution policies out of `<algorithm>` preserves the optimization in libstdc++ and MSVC STL where serial-only translation units skip parsing parallel algorithm implementations.",
      "**Realistic toolchain header weight:** Moving parallel dispatch hooks into `<execution_policy>` shields callers from P2300 senders, though `std::is_execution_policy` users on MSVC STL and libstdc++ still pull in parallel backends and scheduler-backed vendor policies could reintroduce heavy dependencies.",
      "**Freestanding wording regression:** Drafted against a slightly stale working draft, P4470R1 drops the C++26 freestanding annotations from P2976R1 on `std::is_execution_policy` and leaves stale `<execution>` cross-references and split feature-test macros for LWG to repair."
    ],
    "artworkCaption": "Carving `<execution_policy>` out of `<execution>` rescues C++17 parallel algorithms from C++26's senders and receivers machinery while keeping `<algorithm>` lean for serial builds.",
    "artwork": "assets/artwork/p4470r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a slim policy booklet carved from a gear-packed execution folio, linked by a ribbon while hands reapply a seal beside an untouched algorithm volume."
  },
  {
    "paperId": "P4472R0",
    "mailing": "2026-12",
    "paperTitle": "Response to P4465R0",
    "authors": [
      "Peter Bindels",
      "Nathan Baggs",
      "Timur Doumler",
      "Fabio Fracassi",
      "Tom Honermann",
      "Patrizia Kaye",
      "Nevin Liber",
      "Nicole Mazzuca",
      "Ryan McDougall",
      "René Ferdinand Rivera Morell",
      "Balog Pál"
    ],
    "authorSlugs": [
      "peter-bindels",
      "nathan-baggs",
      "timur-doumler",
      "fabio-fracassi",
      "tom-honermann",
      "patrizia-kaye",
      "nevin-liber",
      "nicole-mazzuca",
      "ryan-mcdougall",
      "rene-ferdinand-rivera-morell",
      "balog-pal"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4472R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4472r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Checking Off Stroustrup's List While Skipping the Ballot",
    "wireHeadline": "P4472R0 Rebuts Stroustrup on C++26 Contracts as Búzios Splits Rescue Plan",
    "summary": "Peter Bindels and ten co-authors answer Bjarne Stroustrup's P4465R0 by defending C++26 Contracts and proposing P4451R0 and P3097R3 to add an always-enforced label and virtual functions. At Búzios, WG21 kept Contracts and rushed P4451R2 into `<contracts>` while EWG rejected virtual functions 7 to 45, sending vendor-divergent semantics into a second DIS ballot.",
    "takeaways": [
      "**Mixed-Mode Link Hazards:** P4472R0 claims minimal implementation-defined behavior before defending vendor-specific evaluation semantics, sidestepping how mixed-mode builds let COMDAT deduplication silently pick which inline or template contract checks survive at link time.",
      "**Late-Stage Patch Friction:** Blurring DIS and FDIS overlooks ISO's ban on technical additions at the final approval stage, and rushing P4451R2 into C++26 forced N5071 to renumber C++29's feature-test macro for P3097R3 retroactively.",
      "**Governance Over Checklists:** Treating P4465R0 as a six-item feature quiz skips Stroustrup's warning about WG21's first failed DIS ballot in thirty years, where SC 22 P-members split 12 to 8 and ten National Bodies asked to remove Contracts."
    ],
    "artworkCaption": "P4472R0's bid to answer Stroustrup's P4465R0 with two C++26 patches split in Búzios, where WG21 rushed P4451R2's `<contracts>` label through while EWG rejected virtual functions 7 to 45.",
    "artwork": "assets/artwork/p4472r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway inspector ticking a checklist past a locked ballot box and track brake as a mechanic bolts half a split steel patch."
  },
  {
    "paperId": "P4473R0",
    "mailing": "2026-12",
    "paperTitle": "C++26 should not ship implicit access breaking (FI-064)",
    "authors": [
      "Lauri Ojell-Vasama"
    ],
    "authorSlugs": [
      "lauri-ojell-vasama"
    ],
    "groups": [
      "SG7",
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "reflection-and-compile-time",
    "categoryLabel": "Reflection & Compile-Time",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4473R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4473r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Why Búzios Rejected FI-064 Without Answering Its Best Argument",
    "wireHeadline": "EWG Rejects FI-064 and P4473R0 Bid to Curb Unchecked Splicing in C++26",
    "summary": "Backing Finland's comment FI-064, Lauri Ojell-Vasama's P4473R0 asks WG21 to check access at the splice point rather than letting reflection queries expose `private` fields to mutation. EWG rejected the late position paper 7 to 43 in Búzios, since naive splice-time checks break `friend` helper delegation while toolchains already implement Hagenberg's model, locking in unchecked splicing.",
    "takeaways": [
      "**Broken Auditability Story:** Benign metadata traits must invoke `access_context::unchecked()` just to inspect `private` member layout, flooding code searches with false positives while separate libraries splice into internal `std::vector` pointers.",
      "**Friend Delegation Trap:** Enforcing access checks at the splice expression rejects delegation whenever a befriended entry point passes a member reflection to a generic helper template outside the `friend` scope, forcing designs to either fracture reflection equality with an accessibility bit or pass explicit contexts into splices.",
      "**Irreversible Ecosystem Ratchet:** With GCC 16.1, EDG 7.0, and Bloomberg's Clang fork already implementing Hagenberg's P3547R1 model during a narrow ISO ballot-repair window, C++26 will ship an unchecked splicing surface that downstream libraries will freeze into permanent compatibility obligations."
    ],
    "artworkCaption": "EWG's 7-to-43 vote against P4473R0 in Búzios leaves C++26 reflection free to cross from reading `private` class blueprints to mutating live internal state.",
    "artwork": "assets/artwork/p4473r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a watchmaker measuring a glass-domed private clock with dividers while a hand wrenches open its ratcheted side hatch beneath shattered unchecked alarm bells."
  },
  {
    "paperId": "P4474R0",
    "mailing": "2026-12",
    "paperTitle": "runtime_assert - A Recoverable Assertion with Customizable Failure Handler As An Alternative To Full",
    "authors": [
      "Jonathan Grant"
    ],
    "authorSlugs": [
      "jonathan-grant"
    ],
    "groups": [
      "EWGI"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4474R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4474r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Recoverable Assertion Macro Cannot Replace Contracts",
    "wireHeadline": "P4474R0 Pitches Recoverable Assertion Macro to EWGI After C++26 P2900 Ballot Rejection",
    "summary": "Routed to EWGI after National Bodies disapproved the C++26 Draft International Standard over P2900, Jonathan Grant's P4474R0 proposes replacing language-level contracts with an always-on `runtime_assert` macro and a mutable global callback. Its prototype introduces data races and process-wide handler hijacking, while returning or throwing from failed assertions either continues past broken invariants or terminates inside `noexcept` code.",
    "takeaways": [
      "**Broken Recovery Semantics:** Returning from a failed `runtime_assert` walks execution straight into violated invariants such as null-pointer dereferences, while throwing from a global callback fails on exception-disabled and freestanding targets and terminates inside destructors or `noexcept` functions.",
      "**Global Callback Hazards:** A runtime-mutable global handler pointer introduces data races in the prototype, forces shared libraries to fight over one process-wide slot, and places an indirect call at every check that impedes optimization and exposes a writable control-flow target.",
      "**Missed P2900 Lessons:** The C++26 ballot disapproval stemmed from declaration-attached preconditions, virtual dispatch, and mixed-flag one-definition-rule interactions, whereas P4474R0 offers a twenty-line preprocessor wrapper that users can already write outside ISO/IEC 14882."
    ],
    "artworkCaption": "Routing `runtime_assert` failures through one runtime-mutable global callback trades P2900's language-level contract checks for process-wide handler contention and execution paths that continue straight into broken invariants.",
    "artwork": "assets/artwork/p4474r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of three railway signalmen wrestling over a GLOBAL HANDLER switch lever as a steam locomotive approaches a broken wooden ASSERT barrier above a ravine."
  },
  {
    "paperId": "P4475R0",
    "mailing": "2026-12",
    "paperTitle": "Reconsidering SGs in the WG21 Process",
    "authors": [
      "Matthias Kretz"
    ],
    "authorSlugs": [
      "matthias-kretz"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4475R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4475r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Study Groups Were Never Supposed to Own the Design",
    "wireHeadline": "P4475R0 Urges WG21 Study Groups to Map Tradeoffs and Leave Design Choices to Evolution",
    "summary": "Entering WG21 review in the post-Búzios 2026-12 mailing, Matthias Kretz's P4475R0 proposes refocusing Study Groups on mapping alternatives and tradeoffs for EWG and LEWG, or routing settled subgroup designs through a Technical Specification. Because Study Groups meet in parallel with Evolution, treating subgroup polls as baselines sidelines smaller national delegations and defers cross-cutting objections to late ISO ballots.",
    "takeaways": [
      "**Parallel Schedule Hazard:** Running Study Groups alongside EWG and LEWG stretches small National Body delegations thin, deferring cross-cutting binary compatibility and header-coupling review until late ISO ballots whenever Evolution treats subgroup polls as settled baselines.",
      "**Provisional Subgroup Advice:** Because domain specialists attend Study Groups to prevent production traps and Evolution queues stay overflowing, letting subgroups pair provisional recommendations with documented alternatives works better than requiring strict neutrality, provided EWG and LEWG reopen every choice freely.",
      "**Technical Specification Path:** Routing complete Study Group designs through a Technical Specification first, just as `std::simd` went from SG1 through a TS before LEWG settled its final C++26 design, lets Evolution evaluate shipping compiler practice before committing ISO/IEC 14882."
    ],
    "artworkCaption": "In P4475R0, SG6 chair Matthias Kretz argues that parallel Study Groups should map open tradeoffs for EWG and LEWG, or test complete designs in a Technical Specification first.",
    "artwork": "assets/artwork/p4475r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of architects examining a tradeoff chart in a central drafting hall, flanked by a parallel side workshop and a courtyard trial yard."
  },
  {
    "paperId": "P4476R0",
    "mailing": "2026-12",
    "paperTitle": "Handling a Rejected DIS",
    "authors": [
      "Daveed Vandevoorde",
      "Paul McKenney",
      "Roger Orr",
      "Bjarne Stroustrup",
      "Michael Wong"
    ],
    "authorSlugs": [
      "daveed-vandevoorde",
      "paul-mckenney",
      "roger-orr",
      "bjarne-stroustrup",
      "michael-wong"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4476R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4476r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "The Direction Group Broke Its Own Rule, and WG21 Voted Past It",
    "wireHeadline": "WG21 Rejects Five-Member Direction Group Call to Cut Contracts From Revised C++26 Draft",
    "summary": "In P4476R0, five of six Direction Group members break their unanimity habit after the rejected C++26 DIS ballot, urging WG21 to cut P2900 contracts for a clean eight-week revised DIS vote. In Búzios, the committee twice voted down removal and grafted the P4451R2 enforcement patch onto `pre` and `contract_assert`, sending a still-contested draft back to SC 22 National Bodies.",
    "takeaways": [
      "**ISO Ballot Realities:** P4476R0 fixes P4465R0 by dropping the unlawful unchanged-FDIS option after ISO/IEC 14882 missed approval, while any Technical Specification detour still faces an eight-week two-thirds SC 22 participating-member vote.",
      "**Rushed Contracts Patch:** GCC and Clang already ship library hardening independently of P2900, whereas Búzios rushed P4451R2 onto `pre` and `contract_assert` via `<contracts>` while leaving exception translation costs, predicate constification, and mixed-flag inline ODR hazards unresolved.",
      "**Floor Votes Versus Ballots:** WG21 voted 56 to 92 and 41 to 90 against cutting P2900 despite the elders' warning, underscoring that predictable SC 22 National Body ballots shape attendance-weighted floor incentives far more than advisory notes."
    ],
    "artworkCaption": "Five Direction Group veterans broke unanimity in P4476R0 to urge pulling P2900 contracts from C++26, yet Búzios voted down removal 41 to 90 and gambled on a rushed `<contracts>` patch.",
    "artwork": "assets/artwork/p4476r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of five elder signalmen urging workers to uncouple a cracked car from a rejected train while a crowd bolts a patch before a ballot gate."
  },
  {
    "paperId": "P4478R1",
    "mailing": "2026-12",
    "paperTitle": "Stopping the train as the least bad option",
    "authors": [
      "Xavier Bonaventura"
    ],
    "authorSlugs": [
      "xavier-bonaventura"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4478R1/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4478r1.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Pulling the Emergency Brake on C++26 Won't Settle Contracts",
    "wireHeadline": "P4478R1 Plan to Cancel C++26 Leaves Contracts Entrenched and Strands Ready Features",
    "summary": "Xavier Bonaventura's P4478R1 proposes cancelling C++26 while keeping P2900 contracts in the working draft and freezing new major features. Although cancelling Edition 8 drew an 80 to 54 plurality in Búzios before WG21 rushed P4451R2 into a second enquiry draft, halting the train entrenches contracts, locks reflection and hardened containers away, and invites divergent C++26 compiler snapshots.",
    "takeaways": [
      "**ISO Ballot Rules:** Negative enquiry votes under the ISO/IEC Directives require technical comments on issues like mixed-mode translation units and safety-critical builds, and formally cancelling Edition 8 requires a decision by parent subcommittee SC 22 rather than WG21 alone.",
      "**Incumbency and Fragmentation:** Keeping P2900 in the working draft protects its incumbency while stranding static reflection, SIMD, hardened containers, and checked `std::mdspan` accessors, pushing toolchains toward pre-C++11 snapshot drift as recorded in P1000R9.",
      "**Concentrated Chair Discretion:** Although P4478R1 rightly defends ISO/IEC 14882 compliance against P4454R0's non-ISO forks, letting the convenor and subgroup chairs judge major features and ballot readiness concentrates gatekeeping in the leadership layer that discounted National Body warnings."
    ],
    "artworkCaption": "Pulling the emergency brake on C++26 to keep P2900 contracts onboard strands reflection, SIMD, and hardened containers at the station while WG21 gambles on P4451R2 in a second enquiry ballot.",
    "artwork": "assets/artwork/p4478r1-artwork.jpg",
    "artworkAlt": "Graphite illustration of a locked emergency brake halting a train beneath a HALT sign while engineers patch a cracked fixture as crates wait and railcars diverge."
  },
  {
    "paperId": "P4480R0",
    "mailing": "2026-12",
    "paperTitle": "Alternative Directions for C++26",
    "authors": [
      "Jeff Garland"
    ],
    "authorSlugs": [
      "jeff-garland"
    ],
    "groups": [
      "EWG",
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4480R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4480r0.html",
    "publishedAt": "2026-12-18",
    "model": "gemini-4-neon-1m-high",
    "headline": "When Keeping One Feature Means Rewriting ISO Rules",
    "wireHeadline": "Vice-Convenor Dissent P4480R0 Urges WG21 to Keep C++26 Contracts After Ballot Defeat",
    "summary": "In P4480R0, Vice-Convenor Jeff Garland dissents from the Direction Group's P4476R0 recommendation to remove P2900 Contracts after C++26 failed its enquiry ballot, proposing mediated talks, skipping C++26, or a temporary optional appendix. Each workaround collides with ISO procedure, and the Búzios plenary instead rushed the P4451R2 subset into a repeat ballot with linkage, exception-handling, and cross-vendor readiness gaps intact.",
    "takeaways": [
      "**ISO Ballot Thresholds:** C++26 missed both SC 22 enquiry ballot bars with a 12-to-8 participating vote and a 13-to-9 overall tally, as ten National Bodies requested removing Contracts.",
      "**Unresolved Toolchain Seams:** Only GCC 16 ships experimental Contracts while Clang and EDG sit on private forks, MSVC holds a sustained objection in P3506R0, and GCC maintainer Jason Merrill urged deferral in P4483R0 over translation-unit enforcement, MSVC exception ABI overhead, and const-qualification friction.",
      "**Optional Appendix Pitfalls:** ISO rules govern Technical Specifications as standalone publications rather than expiring appendices inside ISO/IEC 14882, and making `pre`, `post`, `contract_assert`, and `<contracts>` optional in C++26 would split portable code across two dialects."
    ],
    "artworkCaption": "To keep P2900 Contracts after ten National Bodies requested removal, P4480R0 trades P1000R9 schedule discipline for skipping C++26 or embedding an optional appendix that collides with ISO rules and `<contracts>` portability.",
    "artwork": "assets/artwork/p4480r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a stationmaster rewriting an open rulebook beside a padlocked iron railway gate halting an express train fitted with an unfinished wooden sidecar."
  },
  {
    "paperId": "P4483R0",
    "mailing": "2026-12",
    "paperTitle": "The Contracts Discourse, and What Now?",
    "authors": [
      "Jason Merrill"
    ],
    "authorSlugs": [
      "jason-merrill"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4483R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4483r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Jason Merrill Drew the Cleanest Exit Before Búzios, and WG21 Walked Past It",
    "wireHeadline": "Jason Merrill Urged Deferring C++26 Contracts to C++29 Before WG21 Chose a Patch",
    "summary": "Written on the eve of Búzios after the N5050 ballot failed, Jason Merrill's P4483R0 proposed pulling P2900 contracts from C++26 while keeping them in C++29 to resolve disputes over guaranteed enforcement, exception translation, and `const` predicates. WG21 twice rejected removal and patched P4451R2's always-enforced label into a revised C++26 draft now facing an eight-week ISO enquiry ballot.",
    "takeaways": [
      "**Libstdc++ migration ledger:** Converting libstdc++ hardening checks to `contract_assert` caught three assignment-versus-equality typos dating back to 2005 while forcing `const` overloads and uncovering a compiler bug.",
      "**Predicate exception translation:** Requiring implementations to catch predicate exceptions as contract violations raises cost questions on MSVC's exception-handling ABI while deferring configurable control to C++29 proposals like P3400 and P4324.",
      "**Búzios plenary gamble:** WG21 voted 56 to 92 and 41 to 90 against deferring contracts, splicing P4451R2's always-enforced label into C++26 in four days while leaving deeper disputes exposed to the next ballot."
    ],
    "artworkCaption": "On the eve of Búzios, Jason Merrill mapped a calm C++29 exit ramp for P2900 contracts before WG21 voted twice to keep them in C++26 with a four-day P4451R2 patch.",
    "artwork": "assets/artwork/p4483r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a locomotive bypassing a switchman beside a NEXT TRAIN sign while mechanics bolt a patch onto a steaming railcar approaching a STOP signal brake."
  },
  {
    "paperId": "P4484R0",
    "mailing": "2026-12",
    "paperTitle": "An alternative to operator template, a conversion function",
    "authors": [
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "ville-voutilainen"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4484R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4484r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Counting Special Rules Is Easier Than Weighing Them",
    "wireHeadline": "P4484R0 Counters operator template With Conversion Hook for Template Parameters",
    "summary": "Backed by a GCC and libstdc++ prototype for EWG, Ville Voutilainen's P4484R0 counters Barry Revzin's P4340R1 by replacing `operator template` with a conversion function to `template_object_info` in `<meta>` for class constant template parameters. EWG must weigh cleaner declaration syntax against `<meta>` header coupling, a second-class type that breaks C++26 member reflection, and unfinished direct-call wording.",
    "takeaways": [
      "**Mandatory header coupling:** Under P4484R0, every user class that defaults or deletes its structural hook must include `<meta>` to name `template_object_info`, whereas P4340R1 keeps `operator template` declarations header-free unless a custom body calls reflection utilities.",
      "**Second-class return type:** Banning `template_object_info` from type template arguments blocks `auto` deduction, standard type traits, and generic C++26 reflection code that iterates over a class's implicitly declared conversion functions.",
      "**Unfinished direct-call wording:** Lifting P4340R1's call ban leaves direct calls to defaulted conversions unspecified in normative wording and bypasses the checks performed during template parameter object creation, whereas `reflect_constant` already handles scalars, pointers, and classes uniformly."
    ],
    "artworkCaption": "Backed by a GCC prototype, P4484R0 trades P4340R1's `operator template` spelling for a `<meta>` conversion function that taxes user headers and collides with C++26 member reflection.",
    "artwork": "assets/artwork/p4484r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a balance scale labeled RULES outweighing light weights with dark blocks, a chained META ledger tethered to wooden frames, and a jammed caliper."
  },
  {
    "paperId": "P4485R0",
    "mailing": "2026-12",
    "paperTitle": "C++ Standard Library Ready Issues to be moved in Buzios, Nov. 2026",
    "authors": [
      "Jonathan Wakely"
    ],
    "authorSlugs": [
      "jonathan-wakely"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4485R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4485r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Fifty-Four Library Fixes That Walked Quietly Past the C++26 Storm",
    "wireHeadline": "WG21 Routes 54 Library Issue Fixes in P4485R0 to C++29 at Búzios Closing Plenary",
    "summary": "Jonathan Wakely's P4485R0 bundles 54 Library Working Group issue resolutions covering `std::atomic` overflow, C23 `<cmath>` rules, and recent C++26 additions, which WG21 adopted into the C++29 working draft (N5070) at Búzios. Keeping C++26 restricted to formal ballot repairs sent fixes for broken C++26 multidimensional views, reflection, and senders exclusively to C++29 alongside two questionable legacy patches.",
    "takeaways": [
      "**Deferred C++26 Repairs:** Routing P4485R0 exclusively to C++29 leaves broken wording for strided slicing (LWG 4606), reflection substitution (LWG 4576), lvalue sender awaits (LWG 4547), and freestanding `<optional>` (LWG 4586) in the second C++26 enquiry draft, relying on library maintainers to backport the fixes as de facto defect reports.",
      "**Portable Atomics and Math:** LWG 3047 closes a nearly nine-year-old signed overflow undefined-behavior trap on `std::atomic` compound assignment through two's-complement fetch results, while LWG 3172, LWG 4601, and LWG 4614 align C++-only `<cmath>` functions with C23 error handling and compile-time evaluation across GCC, Clang, and Microsoft.",
      "**Omnibus Bundling Risks:** Voting all 54 issues on one closing-plenary poll passed LWG 2592 despite Tim Song's proof that its chrono bit-width bumps still overflow on 64-bit platforms, and reversed array destruction order in LWG 3889 across shipped GCC and Microsoft libraries with only a feature-test macro to flag the silent runtime change."
    ],
    "artworkCaption": "Adopted in one quiet Búzios closing-plenary vote, P4485R0 sweeps 54 standard library fixes into C++29 while C++26 heads to its second enquiry ballot awaiting backports.",
    "artwork": "assets/artwork/p4485r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway switchman diverting a bundled flatbed of crates and gears onto siding 29 past an empty booth while crews repair locomotive 26."
  },
  {
    "paperId": "P4488R0",
    "mailing": "2026-12",
    "paperTitle": "Core Language Working Group \"ready\" Issues for the November, 2026 meeting",
    "authors": [
      "Jens Maurer"
    ],
    "authorSlugs": [
      "jens-maurer"
    ],
    "groups": [
      "CWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4488R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4488r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Forty Core Fixes Landed in Búzios, and Only Two Made C++26",
    "wireHeadline": "WG21 Clears 40 Core Language Issues in P4488R0 as Ballot Rules Limit C++26 DIS Edits",
    "summary": "Jens Maurer's P4488R0 packages forty Core Language Working Group fixes adopted at the November 2026 Búzios plenary across Contracts, Reflection, C23 compatibility, and compiler divergences. Because ISO enquiry rules tie revised C++26 Draft International Standard changes to ballot comments, only two editorial cleanups entered that draft while thirty-six Defect Reports and two regression patches went to C++29.",
    "takeaways": [
      "**C++26 Defect Reports:** Eight substantive fixes for Contracts, Reflection, and expansion statements, covering throwing postcondition cleanup in CWG 3240 and qualified `std::meta::info` initialization in CWG 3201, landed in C++29 as Defect Reports that GCC, Clang, MSVC, and EDG will apply retroactively in C++26 mode.",
      "**Portable representation guarantees:** CWG 3197 matches C23 by guaranteeing that all-zero value bits represent zero for every integer type and false for `bool` after `memset` or zero-filled allocation, while CWG 3144 requires consistent `sizeof` and padding placement between compile-time evaluation and runtime.",
      "**Toolchain and wording repairs:** Targeted resolutions close real compiler divergences across constrained `explicit` copy constructors in CWG 3234, composite pointer-to-member types in CWG 3137, and nested lambda pack expansions in CWG 3218, alongside paper-only bugs like CWG 3222 deleting module fragments after preprocessing."
    ],
    "artworkCaption": "Búzios plenary triage splits Jens Maurer's forty P4488R0 Core Language fixes, sending two ballot-linked style cleanups into the revised C++26 draft while thirty-eight substantive repairs land in C++29 alone.",
    "artwork": "assets/artwork/p4488r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway switchman diverting heavy gear-laden flatcars to a C++29 siding while two tiny handcars pass through a stone C++26 arch."
  },
  {
    "paperId": "P4489R0",
    "mailing": "2026-12",
    "paperTitle": "An impldefined label next to the enforced one, and no short syntax in C++26",
    "authors": [
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "ville-voutilainen"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4489R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4489r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Outlawing Bare Contracts to Save C++26 From Its Default",
    "wireHeadline": "EWG and LEWG Reject P4489R0 Bid to Mandate Explicit Labels on C++26 Contracts",
    "summary": "Ville Voutilainen's P4489R0 proposes pairing P4451R2's `enforced` label with an `impldefined` label and outlawing unlabeled contract assertions in C++26 to save the bare syntax for C++29. Joint EWG and LEWG rejected the proposal 16-11-5-20-51 at Búzios, sparing headers a mandatory `<contracts>` dependency while leaving P4451R2's ignorable default and cross-library optimization hazards heading into the revised DIS ballot.",
    "takeaways": [
      "**Universal header coupling:** Because Búzios plenary required ordinary C++ name lookup for contract labels, outlawing bare assertions forces every contract-bearing header to spell out verbose nested namespace qualifications and expose `<contracts>`, a dependency Voutilainen's GCC prototype softened with a non-portable implicit-include compiler flag.",
      "**Inline namespace catch:** Voutilainen spots a genuine defect in P4451R2 where the normative synopsis forgets to place `enforced` inside the unspecified inline namespace promised by its prose to keep C++26 object files link-compatible with future P3400R5 label objects.",
      "**Binary boundary hazards:** Layering `impldefined` onto P4451R2 preserves its cross-translation-unit traps, including unwind paths from throwing violation handlers across non-`noexcept` callers, duplicate predicate checks under existing ABIs, and caller-side branch elision under `enforced` preconditions that triggers undefined behavior when a shared library later relaxes its precondition."
    ],
    "artworkCaption": "At Búzios, joint EWG and LEWG weighed outlawing bare `pre` assertions behind mandatory `<contracts>` labels against freezing an ignorable C++26 default into ISO/IEC 14882, rejecting P4489R0 by 16-11-5-20-51.",
    "artwork": "assets/artwork/p4489r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of an engineer bolting shut a central waterworks conduit flanked by ENFORCED and IMPLDEFINED valves above a mason mortaring a cracked stone foundation."
  },
  {
    "paperId": "P4490R0",
    "mailing": "2026-12",
    "paperTitle": "Member Fences",
    "authors": [
      "Robert Leahy"
    ],
    "authorSlugs": [
      "robert-leahy"
    ],
    "groups": [
      "SG1",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4490R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4490r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Member Fences Missed Their Own Best Argument",
    "wireHeadline": "Leahy's P4490R0 Proposes Per-Object Atomic Fences With Unfinished Coherence Wording",
    "summary": "Robert Leahy's P4490R0 enters SG1 and LEWG review in the December 2026 post-Búzios mailing with a proposal to add per-object member fences to `std::atomic`. Because shipping toolchains still lower the call to `std::atomic_thread_fence`, advancing the paper requires making the overlooked ThreadSanitizer case while repairing sequential-consistency coherence rules and `std::atomic_ref` coverage.",
    "takeaways": [
      "**Thread-wide barrier lowering:** Hardware barriers on x86-64, ARM64, RISC-V, and PowerPC operate on core load and store buffers, meaning shipping GCC and LLVM toolchains lower a `std::atomic` member fence directly to `std::atomic_thread_fence`.",
      "**Overlooked ThreadSanitizer payoff:** Scoping a fence to a `std::atomic` object hands the variable's address to the library and toolchain in portable C++, replacing non-standard ThreadSanitizer annotations in Clang and GCC while P4490R0 focuses only on narrowing synchronization scope.",
      "**Coherence and library gaps:** P4490R0 adds member fences to the sequentially consistent total order while leaving the four coherence-ordering rules written only for plain fences, and its library wording skips `std::atomic_ref`, atomic flags, smart-pointer specializations, and the `volatile` lock-free constraint."
    ],
    "artworkCaption": "P4490R0 narrows a fence to one `std::atomic` object on paper, even as hardware barriers stay core-wide and the strongest case for per-object tracking sits with ThreadSanitizer.",
    "artwork": "assets/artwork/p4490r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of an engineer tightening a SINGLE waterworks valve linked underground to a massive GLOBAL canal floodgate while an inspector with calipers studies the tagged collar."
  },
  {
    "paperId": "P4493R0",
    "mailing": "2026-12",
    "paperTitle": "Clarifying Contract Behavior on Nonthrowing Virtual Functions",
    "authors": [
      "Joshua Berne",
      "Hubert Tong",
      "Timur Doumler"
    ],
    "authorSlugs": [
      "joshua-berne",
      "hubert-tong",
      "timur-doumler"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4493R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4493r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "When a Virtual Base Allows Exceptions and Its Override Does Not",
    "wireHeadline": "P4493R0 Fixes C++29 Virtual Contract Exception Rules for Nonthrowing Overrides",
    "summary": "Submitted to EWG after Búzios, P4493R0 by Joshua Berne, Timur Doumler, and Hubert Tong ties exception handling for C++29 virtual contract assertions to the declaration where each assertion appears rather than the dynamic overrider. The fix lets throwing violation handlers propagate from caller-facing base checks while routing `noexcept` override violations to `std::terminate`, preserving vtable ABIs and patching CWG3240 return-object destruction.",
    "takeaways": [
      "**Vtable ABI Preservation:** Governing caller-facing `pre` and `post` checks by the static base declaration preserves local call-site reasoning and keeps Itanium and MSVC vtable layouts intact.",
      "**Return Object Unwinding:** Broadening CWG3240 to the function call being returned from ensures non-trivial values returned from a `noexcept` override still run their destructors when a throwing base postcondition fails.",
      "**Prototype Toolchain Reality:** Virtual contract support currently lives only in experimental GCC and Clang forks while upstream GCC 16 rejects virtual `pre` and `post`, vindicating EWG's Búzios vote to keep P3097R3 on the C++29 track."
    ],
    "artworkCaption": "P4493R0 draws the exception boundary between caller-facing base contracts and `noexcept` overrides so throwing violation handlers propagate at the call site while callee violations hit `std::terminate`.",
    "artwork": "assets/artwork/p4493r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a Victorian waterworks valve house split by a riveted NOEXCEPT bulkhead separating an open BASE relief spillway and dismantled canister from an enclosed turbine stop."
  },
  {
    "paperId": "P4502R0",
    "mailing": "2026-12",
    "paperTitle": "An approach for alleviating mixed-mode woes with inline functions and contracts",
    "authors": [
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "ville-voutilainen"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4502R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4502r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Splitting Symbols to Stop Contract Link-Order Roulette",
    "wireHeadline": "P4502R0 Brings GCC Symbol-Variant Mangling to EWG to Tame Mixed-Mode Inline Contracts",
    "summary": "Targeting EWG for C++29 in the December 2026 post-Búzios mailing, Ville Voutilainen's P4502R0 pairs a GCC prototype with wording that hashes contract settings into mangled `inline` symbol names to prevent mixed-mode linker roulette. Standardizing variant symbols requires relaxing function-pointer equality, exposing tough trade-offs around callback deregistration, transitive `std::vector` code bloat, and Clang and MSVC portability.",
    "takeaways": [
      "**Variant Symbol Mangling:** Appending a configuration hash to vague-linkage symbols isolates mixed-mode `inline` calls and hardened `std::vector` checks across static and dynamic linkers while keeping function-local statics and runtime type information unified.",
      "**Function Pointer Fallout:** Making `inline` function-pointer equality unspecified across contract modes can break cross-module callback deregistration, and the GCC pass already clones address-taking wrapper functions beyond what P4502R0's draft wording permits.",
      "**Toolchain and Bloat Hurdles:** Transitive cloning from hardened headers and fingerprint changes across compiler upgrades risk doubling binary size, while the ELF-only GCC prototype still needs Clang, MSVC, and Mach-O validation."
    ],
    "artworkCaption": "P4502R0 stops static and dynamic linkers from collapsing mixed-mode `inline` functions into a single weak symbol, trading strict function-pointer identity for deterministic contract checking in C++29.",
    "artwork": "assets/artwork/p4502r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway switching yard splitting stamped observe and ignore railcars across a single stone bridge arch beside two mismatched keys and multiplying sidings."
  },
  {
    "paperId": "P4503R0",
    "mailing": "2026-12",
    "paperTitle": "optional pointer accessor namin",
    "authors": [
      "Tomasz Kamiński"
    ],
    "authorSlugs": [
      "tomasz-kaminski"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4503R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4503r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Why `get_ptr` Is Still the Least Bad Name on `std::optional`",
    "wireHeadline": "P4503R0 Reopens C++29 std::optional Pointer Accessor Name Days After Plenary Vote",
    "summary": "Barely nine days after the Búzios plenary voted P4189R0 into C++29, Tomasz Kamiński's P4503R0 asks LEWG to rename `get_ptr` on `std::optional` to `pointer` or `address` while ruling out `data`. Reopening a name that already cleared LEWG, LWG, and libc++ would trade Boost.Optional compatibility for collisions with standard `pointer` type aliases and void-pointer `address` semantics.",
    "takeaways": [
      "**Library Naming Collisions:** Standard views like span and string view join containers, iterators, and allocators in reserving `pointer` for nested type aliases, while `address` on coroutine handles and atomic references returns an untyped void pointer.",
      "**Ranges Customization Trap:** Adding a null-returning `data` member to `std::optional`, a contiguous range since C++26 under P3168R2, would hijack the ranges data customization point and add a branch where empty non-reference optionals can return uninitialized storage without branching.",
      "**Settled Precedent Holds:** LEWG already rejected renaming `get_ptr` at Brno before advancing P4189R0 on a 20-to-2 vote, and keeping the two-decade Boost.Optional name preserves drop-in migration while leaving committee time for Nevin Liber's P4289R0."
    ],
    "artworkCaption": "Weighing every rival name on `std::optional` confirms why `get_ptr` won at Brno and Búzios: `data` hijacks contiguous ranges, `address` implies a void pointer, and `pointer` clashes with member type aliases.",
    "artwork": "assets/artwork/p4503r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a civic library catalogue drawer labeled GET_PTR beside an ink-wet sealed ledger, while calipers test rival POINTER and DATA plates jamming against uniform dividers."
  },
  {
    "paperId": "P4504R0",
    "mailing": "2026-12",
    "paperTitle": "using floatN_t = _FloatN;",
    "authors": [
      "Jan Schultke"
    ],
    "authorSlugs": [
      "jan-schultke"
    ],
    "groups": [
      "SG22"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "c-compatibility",
    "categoryLabel": "C Compatibility",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4504R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4504r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Closing the C++23 Float Compatibility Gap Without Getting Ahead of WG14",
    "wireHeadline": "P4504R0 Moves to Bind C++ Extended Floats to C23 Keywords Before WG14 Names Bfloat16",
    "summary": "Filed for SG22 after P3935R4 cut C23's suffixed `<cmath>` functions, Jan Schultke's P4504R0 promotes C23's four binary interchange float names plus `_Bfloat16` into unconditional keywords backing `<stdfloat>`. Binding the C23 types closes the `std::float32_t` and `_Float32` ABI gap, while inventing `_Bfloat16` ahead of WG14 and colliding with deployed glibc headers risk avoidable incompatibility.",
    "takeaways": [
      "**C23 Float ABI Gap:** Leaving `<stdfloat>` backing types implementation-defined in C++23 permits distinct mangling and calling conventions between `std::float32_t` and `_Float32`, which already forced P3935R4 to drop C23's suffixed `<cmath>` functions.",
      "**Premature Bfloat16 Keyword:** WG14 is still in early C2y discussions on bfloat16 and GCC maps its alias to a double-underscore extension, so reserving `_Bfloat16` unilaterally in WG21 gambles on C's reserved underscore-capital namespace before C chooses a spelling.",
      "**Toolchain and Glibc Hurdles:** Only GCC and libstdc++ ship `<stdfloat>` with all four C23 keywords today, and turning `_Float32` into an unconditional keyword on compilers like Clang triggers syntax errors in deployed Linux glibc fallback typedefs alongside GCC's separate C and C++ `_Float128` mangling."
    ],
    "artworkCaption": "P4504R0 bridges C++23's `<stdfloat>` aliases to C23's fixed-width float keywords for ABI compatibility, yet reaches into WG14's reserved namespace by proposing `_Bfloat16` before C2y chooses a spelling.",
    "artwork": "assets/artwork/p4504r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of flanged cast-iron pipes bridging a waterworks trench while an engineer wrenches a strained pipe toward a RESERVED bulkhead beside a FALLBACK bypass valve."
  },
  {
    "paperId": "P4506R0",
    "mailing": "2026-12",
    "paperTitle": "Coroutine Frame Allocator Customization Without Parameter Pollution",
    "authors": [
      "Vinnie Falco",
      "Ville Voutilainen",
      "Krystian Stasiowski"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "ville-voutilainen",
      "krystian-stasiowski"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4506R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4506r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "A Thread-Local Slot for Coroutine Frames Only Solves the Easy Half",
    "wireHeadline": "P4506R0 Evaluates Thread-Local Coroutine Allocators Amid Suspension Safety Gaps",
    "summary": "In the post-Búzios mailing, Vinnie Falco, Ville Voutilainen, and Krystian Stasiowski submit P4506R0 as an informational evaluation of an out-of-line `<memory_resource>` coroutine allocator slot and guard, backed by libstdc++ and libc++ prototypes. While the slot avoids `std::allocator_arg_t` signature pollution, `co_await` suspensions still drop allocators across uncoordinated tasks and risk dangling-arena crashes on unguarded resumptions.",
    "takeaways": [
      "**Runtime ABI Isolation:** Moving the getter and setter out of line inside `<memory_resource>` prevents `thread_local` symbol splits across shared libraries in working libstdc++ and libc++ prototypes while avoiding defaulted or compiler-hidden allocator parameters that break function pointers and type-erased callables.",
      "**Suspension Safety Asymmetry:** Because the slot only bridges synchronous `operator new` calls, preserving allocators across `co_await` requires an unstandardized resumption protocol like P4003R4, and any unguarded raw resumption by a legacy executor can leave a dangling scoped-arena pointer parked on the thread.",
      "**Platform Deployment Seams:** Production rollout still faces an unprototyped Windows STL satellite DLL that silently falls back to the global heap past 4,080 fiber-local slots, Apple OS runtime availability gates, and plugin-unload crashes from virtual pointers stored in frame footers."
    ],
    "artworkCaption": "P4506R0 routes custom allocators into coroutine `operator new` through an out-of-line `<memory_resource>` slot, yet the bridge stops at `co_await` unless every resuming caller guards the thread.",
    "artwork": "assets/artwork/p4506r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of an unfinished stone viaduct labeled SLOT ending at SUSPEND, a dangling hook above a lower cart, and an engineer locking a GUARD gate."
  },
  {
    "paperId": "P4507R0",
    "mailing": "2026-12",
    "paperTitle": "Against unbounded null-termination in null_sentinel",
    "authors": [
      "Tomasz Kamiński",
      "Jonathan Wakely"
    ],
    "authorSlugs": [
      "tomasz-kaminski",
      "jonathan-wakely"
    ],
    "groups": [
      "SG9",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4507R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4507r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Putting Guardrails Back on Null-Terminated Ranges",
    "wireHeadline": "P4507R0 Reworks Held C++29 Null-Sentinel Ranges to Stop Unbounded Buffer Reads",
    "summary": "After LWG paused P3705R2 despite a 20-0 LEWG vote for C++29, Tomasz Kamiński and Jonathan Wakely introduce P4507R0 to require bounded ranges in `views::null_term` and `null_sentinel` instead of decaying arrays into unbounded pointers. Unbounded scans now demand `std::unreachable_sentinel` explicitly, while SG9 and LEWG must weigh a separate logical-negation test against losing `std::byte` support.",
    "takeaways": [
      "**Bounded range normalization:** Wrapping an end sentinel inside `null_sentinel` halts unterminated buffers at capacity, forces raw-pointer scans to pass `std::unreachable_sentinel`, and collapses contiguous sized borrowed buffers into a dynamic-extent `std::span` to avoid template bloat.",
      "**Logical negation trade-offs:** Testing logical negation aligns optional and expected sequences while skipping per-step default construction, though it rejects `std::byte` buffers and zero-terminated scoped enums that rely on value-initialized equality.",
      "**First-revision wording defects:** Before advancing, the specification needs fixes for reversed `std::sentinel_for` arguments, iterator-pair overloads that clash with range-adaptor piping, and omitted header synopsis, freestanding, and feature-test macro entries."
    ],
    "artworkCaption": "In P4507R0, wrapping an end sentinel inside `null_sentinel` stops unterminated buffers at their capacity boundary instead of decaying fixed arrays into unbounded C++29 pointer scans.",
    "artwork": "assets/artwork/p4507r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway inspection car halted by a riveted buffer stop on a measured stone pier beside a locked gate marked UNBOUNDED."
  },
  {
    "paperId": "P4509R0",
    "mailing": "2026-12",
    "paperTitle": "Three Decades of BDE Allocator Rules in ISO C++",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4509R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4509r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Thirty Years of Allocator History and One Live C++26 Ballot",
    "wireHeadline": "P4509R0 Challenges Bloomberg Allocator Legacy Ahead of the Second C++26 Ballot",
    "summary": "Arriving in the December 2026 post-Búzios mailing after the first C++26 Draft International Standard disapproval, Vinnie Falco's P4509R0 traces `std::pmr::polymorphic_allocator`, narrow-contract `noexcept`, trivial relocation, and `std::execution::task` to Bloomberg's BDE allocator rules. Although that single-company thesis oversimplifies independent lifetime, ABI, and hardware constraints, it sharpens the second ballot question of whether `std::execution::task` is ready to ship in C++26.",
    "takeaways": [
      "**Polymorphic Handle Mismatch:** Pairing `std::pmr::memory_resource` with `std::pmr::polymorphic_allocator` borrows external arenas through a fixed handle that degrades cross-arena moves into linear copies and cross-arena swaps into undefined behavior, whereas Boost.JSON preserves value semantics with a tagged ownership pointer.",
      "**Independent ABI Constraints:** Attributing four committee disputes solely to BDE overlooks independent constraints, including stack use-after-free hazards, irreversible `noexcept` ABI commitments, and Apple ARM pointer-authenticated virtual tables that prevent raw `std::memcpy` relocation.",
      "**Coroutine Allocator Trade-Offs:** While `std::execution::task` missed the Hagenberg feature freeze and needed Búzios patch P4453R1 for IE-133, the per-thread allocator slot proposed in P4506R0 adds cross-library runtime ABI state and still assumes hosted per-thread storage."
    ],
    "artworkCaption": "Decades after C++17 paired `std::pmr::memory_resource` with a borrowing handle, the second C++26 ballot tests whether WG21 freezes `std::execution::task` mid-repair or waits one cycle for a durable ABI.",
    "artwork": "assets/artwork/p4509r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of braided conduits feeding a valve manifold being repaired beside an inspector operating a heavy seal press marked BALLOT."
  },
  {
    "paperId": "P4510R0",
    "mailing": "2026-12",
    "paperTitle": "Boundary Constraints and Normative Defects in P4451R2",
    "authors": [
      "Vinnie Falco",
      "John Spicer"
    ],
    "authorSlugs": [
      "vinnie-falco",
      "john-spicer"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4510R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4510r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Forty-Eight Hours in Búzios Left Real Seams in C++26 Contracts",
    "wireHeadline": "P4510R0 Details ABI and Optimizer Risks in C++26 Guaranteed Contracts Patch",
    "summary": "After WG21 voted 90 to 41 at Búzios to keep C++26 Contracts and drafted P4451R2 in two days, Vinnie Falco and John Spicer's P4510R0 audits the guaranteed-check patch before the second enquiry ballot. Beyond two padded counts, cross-object-file optimizer traps, unsettled violation ABI, `<contracts>` coupling, and experimental-only compilers weigh against shipping.",
    "takeaways": [
      "**Optimizer elision hazard:** Guaranteed preconditions let callers optimize away redundant guards, turning a later shared-library precondition relaxation into silent undefined behavior across separately compiled binaries.",
      "**Unsettled binary boundary:** Ratifying P4451R2 locks in `<contracts>` lookup syntax from unapproved P3400R5 and global violation-handler linkage while GCC emits 32-byte violation records, C++29 prototypes use 8-byte pointers, and implementation coverage rests solely on unreleased compiler branches.",
      "**ISO schedule friction:** Even after discounting two padded counts over a pre-merge macro mix-up and dependent template labels, National Bodies and SC 22 must weigh messy post-DIS procedural forks under ISO's three-year limit against permanent C++26 ABI mistakes."
    ],
    "artworkCaption": "Drafting P4451R2 in two days after WG21's 90 to 41 Búzios vote kept C++26 Contracts alive while baking `<contracts>` coupling, optimizer traps, and unsettled ABI into the ballot draft.",
    "artwork": "assets/artwork/p4510r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a stone bridge with a rough iron splice plate bolted across a mismatched deck seam, removed guardrails, and an engineer mortaring a stone labeled FINAL."
  },
  {
    "paperId": "P4513R0",
    "mailing": "2026-12",
    "paperTitle": "One Continuation Handle at the Reactor Boundary",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4513R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4513r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "One Handle at the Reactor Boundary Has Two Real Wins and an Unfinished ABI",
    "wireHeadline": "P4513R0 Backs Single Coroutine Handle for Byte-Stream Reactors Amid Compiler ABI Hurdles",
    "summary": "In post-Búzios architecture note P4513R0 for SG1 and LEWG, Vinnie Falco argues that byte-stream reactors should standardize on `std::coroutine_handle` so coroutines and `std::execution` senders share one runtime. The paper pinpoints C++26 sender gaps on buffered streams, though its `std::frame_cb` dependency in P4126R2 needs toolchain ABI sign-off before C++26 libraries freeze.",
    "takeaways": [
      "**Buffered Stream Advantages:** Coroutine `co_await` checks readiness before suspending and pairs with symmetric transfer for constant-stack loops, bypassing the upfront suspension, extra reschedule hops, and `void`-return stack growth that C++26 `std::execution` triggers on warm user-space buffers.",
      "**Allocation Count Parity:** While P4513R0's headline tables pit handle streams against uncached sender wrappers, Ian Petersen's P4223R2 shows that caching one reusable read slot delivers zero per-read heap allocations in either erased stream model.",
      "**Unsettled Toolchain ABI:** Adopting P4126R2's `std::frame_cb` requires GCC, Clang, MSVC, and EDG maintainers to settle pre-frame register layout and ARM64e pointer signing before C++26 libraries freeze their awaitable connection types, while P4513R0's own sample bridge still needs fixes for a post-resume lifetime race and whole-socket cancellation."
    ],
    "artworkCaption": "Coroutines and `std::execution` senders meet at a single `std::coroutine_handle` reactor boundary, shifting the real contest to buffered user-space streams and `std::frame_cb` compiler ABI layout.",
    "artwork": "assets/artwork/p4513r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of an engineer inspecting a full buffer cistern beside two conduits meeting at one valve handle, a horizontal relay rail, and an unfinished ABI blueprint."
  },
  {
    "paperId": "P4514R0",
    "mailing": "2026-12",
    "paperTitle": "using a better using-declaration",
    "authors": [
      "Bryan Chen",
      "Chuanqi Xu"
    ],
    "authorSlugs": [
      "bryan-chen",
      "chuanqi-xu"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "core-language",
    "categoryLabel": "Core Language",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4514R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4514r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Braced Using-Declarations Do Not Need the Rest of the Bundle",
    "wireHeadline": "P4514R0 Pitches Rust-Style Grouped Using Imports and Wildcards to Evolution",
    "summary": "After Barry Revzin's minimal P3485R0 stalled in the Evolution Incubator, Bryan Chen and Chuanqi Xu bring P4514R0 and an experimental Clang branch to Evolution, bundling nested braced `using` declarations with namespace aliases, wildcards, and `this` imports. Braced grouping streamlines C++20 module re-exports, whereas the added forms collide with C++ lookup and `export` rules unless Evolution severs the bundle.",
    "takeaways": [
      "**Module Grouping Payoff:** Nested braced `using` grouping preserves existing C++ lookup and ABI behavior while letting C++20 module interfaces factor shared namespace prefixes once across large symbol re-export lists.",
      "**Wildcard Refactoring Trap:** Mapping terminal wildcards to both scoped enumerations and namespace directives breaks the authors' refactoring pitch, since swapping an enum for a namespace fails at class scope, shifts lookup from local shadowing to enclosing-scope flooding, and silently drops module `export` visibility.",
      "**Wording Bugs Favor Splitting:** Incomplete pack-expansion rewrite rules, internal class-scope contradictions, and overloading `this` inside member functions weigh down P4514R0, making the authors' separate polling structure Evolution's cleanest way to advance braced grouping."
    ],
    "artworkCaption": "P4514R0 wraps four incompatible C++ binding rules inside Rust-style braces, leaving Evolution to separate clean `using` grouping from wildcards, aliases, and `this` imports that fracture across scopes and modules.",
    "artwork": "assets/artwork/p4514r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a waterworks engineer unbolting a clean branching pipe manifold labeled PREFIX from mismatched valves and an open spillway flooding over an EXPORT wall."
  },
  {
    "paperId": "P4516R0",
    "mailing": "2026-12",
    "paperTitle": "Make std::jthread accept pointers to member functions taking a stop_token",
    "authors": [
      "Giuseppe D'Angelo"
    ],
    "authorSlugs": [
      "giuseppe-dangelo"
    ],
    "groups": [
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "concurrency-and-async",
    "categoryLabel": "Concurrency & Async",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4516R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4516r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Closing a Six-Year Portability Gap in `std::jthread`",
    "wireHeadline": "P4516R0 Proposes std::jthread Stop-Token Support for Member Function Pointers",
    "summary": "Giuseppe D'Angelo's P4516R0 enters LEWG review in the December 2026 mailing to let `std::jthread` invoke member function pointers taking a `std::stop_token` right after the object. Paired with GCC patches fixing a libstdc++ precedence bug, the paper puts a C++20 Defect Report backport before LEWG to align MSVC, libc++, and strict ISO builds.",
    "takeaways": [
      "**Fallback Precedence Order:** Placing the token-after-object check strictly last fixes a libstdc++ extension bug that silently passed `std::stop_token` into `std::any` parameters while preserving constructor constraints, constructibility traits, binary compatibility, and every existing valid call.",
      "**Deliberate Scope Restraint:** Restricting the third branch to member function pointers keeps parameter order aligned with free functions and lambdas rather than muddying call resolution across plain function pointers and C++23 explicit object member functions.",
      "**Retroactive Portability Fix:** Backporting this roughly ten-line header update as a C++20 Defect Report lets MSVC and libc++ match four years of shipping GCC GNU-mode behavior immediately rather than deferring cross-platform portability until C++29."
    ],
    "artworkCaption": "Slotting `std::stop_token` after the target object only as a final fallback lets `std::jthread` launch member functions portably across toolchains while keeping every existing C++20 call intact.",
    "artwork": "assets/artwork/p4516r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway switching yard where a worker slots a STOP car behind a locomotive beside a FALLBACK switch stand."
  },
  {
    "paperId": "P4517R0",
    "mailing": "2026-12",
    "paperTitle": "Supporting Sovereign Stability Review Through Voluntary WG21 Practices",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4517R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4517r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Voluntary Brakes on an Unbraked Committee",
    "wireHeadline": "P4517R0 Offers Voluntary WG21 Pre-Ballot Practices After C++26 DIS Disapproval",
    "summary": "Filed in December 2026 after SC 22 disapproved the first C++26 Draft International Standard, Vinnie Falco's P4517R0 proposes three voluntary WG21 practices: advance Q&A records with affiliation logs, cross-compiler readiness scorecards, and consolidated study groups. Clearer pre-ballot evidence would ease National Body triage, though curbing WG21's feature velocity still depends on firm SC 22 ballot enforcement.",
    "takeaways": [
      "**Forwarding Poll Transparency:** Mailing P-papers three weeks ahead with Q&A appendices, chair consensus rationales, and member-visible employer affiliations would replace opaque overnight D-paper tallies for small mirror committees, even if author-written summaries risk softening sharp critiques.",
      "**Toolchain Readiness Scorecards:** Expecting compiler vendors to publish multi-year staffing forecasts is optimistic, yet any engineer can assemble a pre-ballot scorecard across GCC, Clang, MSVC, EDG, and standard libraries to expose the implementation bandwidth crunch documented in P3962R0.",
      "**Ballot Box Leverage:** Shrinking fifteen study groups and six parallel tracks would aid small delegations, yet P4517R0 stretches parent-committee ISO rules into internal WG21 analogies and overlooks that Evolution rooms only slow down when SC 22 National Bodies enforce stability at ballot time."
    ],
    "artworkCaption": "Between WG21's six parallel meeting tracks and SC 22's subtractive vote, P4517R0 pitches voluntary three-week records and cross-compiler readiness tables to steady ISO/IEC 14882 before enquiry ballots.",
    "artwork": "assets/artwork/p4517r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a railway inspector at a VOLUNTARY hand-brake console with readiness gauges and an open ledger beside packed parallel tracks and a BALLOT track-stop buffer."
  },
  {
    "paperId": "P4518R0",
    "mailing": "2026-12",
    "paperTitle": "Clear Records for National Body Ballot Comments",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4518R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4518r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Fixing WG21's Broken Ballot Links Is Easy Until You Hit a DIS Vote",
    "wireHeadline": "P4518R0 Proposes Inline Ballot Quotes and Public Dispositions to Fix WG21's Dead Links",
    "summary": "After WG21 locked its GitHub ballot tracker in October 2025, adopted C++26 resolution papers and minutes filled with HTTP 404 links while formal dispositions stayed inside SC 22's restricted portal. In the post-Búzios mailing, Vinnie Falco's P4518R0 proposes inline comment quotes and anonymized disposition N-papers like N4858, though ISO vote-disclosure rules complicate country-tagged Draft International Standard tables.",
    "takeaways": [
      "**External reviewer blind spot:** Locking WG21's GitHub tracker in N5029 spared chairs manual privacy scrubbing, yet HTTP 404 links in papers like P3914R0 and portal-only access to SC 22 N6100 force outside domestic specialists and non-SC 22 ISO voters to reconstruct comment answers by hand.",
      "**Unequal friction between fixes:** Authors can quote public N5028 comments inline in minutes on their own, whereas publishing country-tagged Draft International Standard dispositions, unlike C++20's Committee Draft table N4858, risks exposing Disapprove voters under ISO communication rules unless SC 22 clears and scrubs the prose.",
      "**Convoy fatigue risk:** Arriving inside Falco's 24-paper December 2026 bundle, cataloged in P4199R1 and mostly aimed at C++26 Contracts, coroutine tasks, and WG21 customs, this calm four-page note risks getting waved past despite offering archival hygiene authors can apply immediately."
    ],
    "artworkCaption": "Inline comment quotes can repair WG21's broken ballot links tomorrow while keeping the GitHub tracker private, whereas public country-tagged Draft International Standard dispositions run into ISO vote-secrecy rules.",
    "artwork": "assets/artwork/p4518r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a civic archive where a scholar sorts loose slips beside a padlocked vault, an archivist writes public excerpts, and a registrar scrapes ballot seals."
  },
  {
    "paperId": "P4519R0",
    "mailing": "2026-12",
    "paperTitle": "Sovereign Stewardship of ISO C++: Ballot Severability and Working-Group Reform",
    "authors": [
      "Vinnie Falco"
    ],
    "authorSlugs": [
      "vinnie-falco"
    ],
    "groups": [
      "WG21"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "committee-and-iso-process",
    "categoryLabel": "Committee & ISO Process",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4519R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4519r0.pdf",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Real Defects Inside a Pre-Packaged Ballot Kit",
    "wireHeadline": "P4519R0 Pairs Valid C++26 Defect Audits With Pre-Drafted National Body Ballot Scripts",
    "summary": "After WG21 declined to cut Contracts in Búzios and merged patches P4451R2 and P4453R1, Vinnie Falco's P4519R0 pairs governance reforms with verbatim National Body scripts opposing the second C++26 enquiry draft unless Contracts and `std::execution::task` are removed. While its audits expose real defects in both fixes, promising painless severability overlooks the risk of stalling or cancelling C++26.",
    "takeaways": [
      "**Rushed Contract Compromises:** Adding an always-enforced contract label in P4451R2 forces `<contracts>` into low-level headers, forbids dependent label expressions, permits throwing violation handlers across non-`noexcept` functions, and ships with caller-side checking restricted to one experimental GCC branch.",
      "**Unresolved Coroutine Task Defects:** Even after P4453R1, `std::execution::task` still calls `std::terminate` on scheduler allocation failure inside a `noexcept` start operation, rejects the standard parallel scheduler by default, and locks in a `co_yield` error workaround already slated for C++29 replacement.",
      "**Búzios Math Complicates Severability:** Day 1 polls in N5069 showed stronger room support for cancelling C++26 outright (80 to 54) than for excising Contracts (56 to 92), meaning a second enquiry disapproval puts Static Reflection and Standard Library Hardening at risk under ISO's 36-month clock."
    ],
    "artworkCaption": "P4519R0 wraps genuine defect audits of Contracts and `std::execution::task` inside ready-made National Body ballot scripts, forcing delegates to separate real toolchain bugs from a risky C++26 severability gamble.",
    "artwork": "assets/artwork/p4519r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a cracked stone arch on an oak table between a labeled kit box and a regulator clock, with tools prying the crown."
  },
  {
    "paperId": "P4520R0",
    "mailing": "2026-12",
    "paperTitle": "A response to P4445R0, feedback on the P4324 redesign of contracts",
    "authors": [
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "ville-voutilainen"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4520R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4520r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Fixing Thirty-Five Compiler Bugs Does Not Settle the P4324 Contracts Design",
    "wireHeadline": "P4520R0 Answers Berne Critique With 35 GCC Fixes as EWG Weighs C++29 Contracts",
    "summary": "Ville Voutilainen's P4520R0 answers Joshua Berne's P4445R0 critique of the P4324 contracts redesign, closing 35 of 36 GCC prototype bugs alongside updated companion papers in the post-Búzios mailing. Those fixes retire snapshot defects and challenge P3400's fixed facet menu, while leaving EWG to resolve unstandardized JSON build controls, virtual-table ABI cloning, and permissive handler rules for C++29.",
    "takeaways": [
      "**Library Control Extensibility:** Moving contract evaluation into library control objects turns policies like a `noexcept` evaluation semantic into ordinary C++ code rather than requiring new P3400 language facets for every requested behavior.",
      "**Unstandardized Build Controls:** P4520R0 keeps its P3595-style JSON configuration outside the core proposal while relying on it for binary-builder control, even though swapping control objects in third-party headers alters predicate constification, overload resolution, and exception propagation.",
      "**Toolchain ABI Divergence:** Prototype work spans only Voutilainen's GCC branch and a diverging Clang fork that disagrees on missing queries and non-constant control objects, while mixed-configuration virtual functions rely on P4502R0 symbol cloning across COMDAT groups and virtual tables."
    ],
    "artworkCaption": "Closing 35 prototype bugs in P4520R0 rescues P4324's library-driven contracts from early GCC snapshot failures, leaving EWG to weigh flexible control objects against cross-vendor ABI and build-configuration guarantees.",
    "artwork": "assets/artwork/p4520r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a repaired stone arch model on a drafting table beside removed parts, calipers swapping a keystone, specification papers, and misaligned twin piers."
  },
  {
    "paperId": "P4521R0",
    "mailing": "2026-12",
    "paperTitle": "Resolving ODR woes in inline function contracts - going further",
    "authors": [
      "Ville Voutilainen"
    ],
    "authorSlugs": [
      "ville-voutilainen"
    ],
    "groups": [
      "EWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "contracts-and-safety",
    "categoryLabel": "Contracts & Safety",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4521R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4521r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Making Stock Linkers Reject Mismatched Contracts",
    "wireHeadline": "Voutilainen's GCC Prototype Uses COMDAT Guards to Catch Mismatched Inline Contracts",
    "summary": "Arriving for EWG in the December 2026 post-Búzios mailing, Ville Voutilainen's P4521R0 reports a GCC prototype using COMDAT guard variables and ELF startup checks to reject mismatched inline contracts while preserving function ABI symbols. Following P4451R2's rushed C++26 addition, the experiment highlights tough Windows DLL, Apple Mach-O, and cross-compiler hurdles facing multi-vendor contract enforcement.",
    "takeaways": [
      "**COMDAT linker tripwire:** Embedding a 64-bit MD5 contract hash in both an eight-byte strong guard variable and its COMDAT group signature makes unmodified ELF and static COFF linkers reject mismatched inline definitions while preserving function ABI symbols, even across fully inlined calls, link-time optimization, and C++20 modules.",
      "**Toolchain and platform limits:** Because the prototype relies on ELF or COFF COMDAT groups, ELF symbol interposition with bare startup traps, and GCC-specific syntax-tree hashes, enforcement breaks or goes silent across Apple Mach-O targets, Windows DLL boundaries, and mixed-compiler builds.",
      "**Reality check after Búzios:** Paired with P4502R0's symbol-renaming coexistence approach and arriving just after P4451R2 entered the revised C++26 draft, this informational experiment for C++29 shows that trustworthy composed-build contracts require years of multi-vendor linker and loader engineering."
    ],
    "artworkCaption": "Ville Voutilainen's P4521R0 turns stock COMDAT deduplication into an eight-byte contract tripwire in GCC, while exposing the cross-platform linker and loader engineering still needed for multi-vendor contract guarantees.",
    "artwork": "assets/artwork/p4521r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of two mismatched intake pipes tripping a brass halt latch at a waterworks manifold beside a stone archway and trenches of unfinished plumbing."
  },
  {
    "paperId": "P4688R0",
    "mailing": "2026-12",
    "paperTitle": "Library Support for Pattern Matching",
    "authors": [
      "Zach Laine",
      "Michael Park"
    ],
    "authorSlugs": [
      "zach-laine",
      "michael-park"
    ],
    "groups": [
      "EWG",
      "LEWG"
    ],
    "disposition": "in-review",
    "dispositionLabel": "In Review",
    "category": "standard-library",
    "categoryLabel": "Standard Library",
    "wg21Url": "https://wg21.org/mailing/2026-12/P4688R0/",
    "canonicalUrl": "https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4688r0.html",
    "publishedAt": "2026-12-19",
    "model": "gemini-4-neon-1m-high",
    "headline": "Pattern Matching Gets a Library Companion That Already Trails Its Own Core Paper",
    "wireHeadline": "P4688R0 Proposes Unified Pattern Matching Traits Amid Drift From Core P2688R7",
    "summary": "Following Evolution's Búzios backing of P2688R6, Zach Laine and Michael Park introduce P4688R0 for Library Evolution to unify library pattern matching around `std::alternative_traits`. While its three-mode protocol cleanly models sum types, open containers, and finite domains, the initial draft contradicts its core twin P2688R7, includes broken C++26 sketches, and entangles `<type_traits>` with `<meta>` across freestanding headers.",
    "takeaways": [
      "**Unified trait protocol:** Replacing scattered customization points from P3521R0 and P3527R1, `std::alternative_traits` covers closed sum types, open type-erased containers, and finite value domains while tracking residual states like valueless `std::variant` instances for switch-ready exhaustiveness checks.",
      "**Protocol drift and bugs:** The draft diverges from P2688R7 on open-type cast hooks and emptiness rules, introduces an ambiguous helper constructor, forces unconditional `noexcept` onto fancy unique pointers, and misuses `std::exception_ptr_cast` after P3981R2 changed its C++26 return type.",
      "**Freestanding header layering:** Placing `std::alternative_traits` in `<type_traits>` while its descriptor and raw-pointer machinery rely on reflection from `<meta>` requires compiler-builtin separation, explicit freestanding reflection guarantees, and formal standard wording in the next revision."
    ],
    "artworkCaption": "P4688R0 channels standard-library pattern matching through a single `std::alternative_traits` protocol, even as its unpolished first draft drifts from core twin P2688R7 and pulls `<meta>` reflection into `<type_traits>`.",
    "artwork": "assets/artwork/p4688r0-artwork.jpg",
    "artworkAlt": "Graphite illustration of a signal box manifold channeling three linkages into one lever beside mismatched core and draft schematics above a mirror wired into stone footings."
  }
];
