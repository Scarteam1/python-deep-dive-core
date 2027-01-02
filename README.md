# CPython Runtime Mechanics & Deep Optimization Engine

> ⚙️ **Build Pipeline Status:** `Stable / Production Verification Running`

An architectural deep-dive portfolio focusing on CPython memory optimization, runtime mechanics, and low-level object behaviors. Built systematically to establish the high-performance foundation required for designing large-scale Deep Learning pipelines and AI model serving infrastructure.

## 🧑‍💻 The Engineer Profile
* **Current Role:** Senior Linux Infrastructure Administrator / Support Engineer
* **Target Track:** Core AI System Architect / Production MLOps Infrastructure Engineer

> *"Leveraging a deep foundation in Unix systems administration, kernel process spaces, and configuration tracking to master low-level CPython engine mechanics. This repository serves as a verifiable production pipeline, establishing the hardware-efficient foundation required for large-scale Deep Learning serving systems and automated MLOps lifecycles."*

## 📊 Milestone Tracking Dashboard
  * **Current Progress:** 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 161 / 161 Lectures Completed
- **Engineering Focus:** Python Functional Engine, Numerical Arrays, Raw Machine Learning from Scratch, Multi-Stage Containerization, and Self-Healing MLOps Pipelines.

## 🛠️ Low-Level Dissections Completed

<h3 align="left"><code>⚙️ SECTION 1 : INTRODUCTION (Lectures 1-4)✅</code></h3>

* **Environment Architecture:** Configured local project virtualization anchors, core tracking path environments, and verified base CPython interpreter runtime compilation builds.

<h3 align="left"><code>🗺️ SECTION 2 : A QUICK REFRESHER (Lectures 5-14)✅</code></h3>

* **Control Flow Control Maps:** Implemented standard loop statements, conditional execution patterns, and structural function definition maps to lay the groundwork for production logic testing loops.

<h3 align="left"><code>🧠 SECTION 3 : VARIABLES AND MEMORY (Lectures 15-28)✅</code></h3>

* **Reference Counting Engine:** Probed `sys.getrefcount` pointers to visualize CPython heap allocation and automatic object optimization cycles.
* **Garbage Collection Optimization:** Analyzed cyclic reference traps and designed cleanup strategies using `gc.collect()` to prevent memory leaks in long-running containerized production setups.
* **Object Mutability & Shared Cache:** Dissected unique memory address `id()` lookups to map string interning performance limits and small integer pre-allocation caching strategies.

<h3 align="left"><code>🔢 SECTION 4 : NUMERIC TYPES (Lectures 29-60)✅</code></h3>

* **Dunder Math Architecture:** Mapped high-level mathematical operator symbols (`//`, `%`) directly down to compiled C-API background routines (`__floordiv__`, `__mod__`).
* **Arbitrary Precision Logic:** Explored CPython's internal digit array structures (`ob_digit`) that allow integers to expand dynamically and break standard 64-bit hardware overflow boundaries.
* **Encoding & Telemetry Calibration:** Re-engineered automated markdown injection scripts to bypass local Windows OS file page encoding constraints (`cp1252`), establishing pure hexadecimal Unicode streams for robust telemetry delivery pipelines.

<h3 align="left"><code><b>🗃️ SECTION 5 : FUNCTION PARAMETERS (Lectures 61-78)  ✅</b></code></h3>

* Positional Execution Matrix: Audited sequential variable parameter maps, memory pointer defaults, and dynamic iterable unpacking structures ( `*args` ).
* Keyword-Only Boundary Enforcements: Implemented strict signature separation tokens ( `*` ) and dynamic keyword configurations ( `**kwargs` ) to ensure enterprise API design patterns are immune to silent argument matching data errors.
* Scope Resolution Telemetry: Traced local, non-local, global, and built-in namespace allocation layers ( `LEGB rule` ) across variable scopes and dynamic default runtime sentinel parameters ( `None` ).

<h3 align="left"><code>📌 SECTION 6 : FIRST-CLASS FUNCTIONS (Lectures 79-96) </code>✅</h3>

* **First-Class Object Allocation:** Dissecting the memory mechanics of treating live function pointer references as first-class citizens on the CPython heap.
* **Metadata Telemetry Extraction:** Compiling self-documenting code systems by surgically querying the live compiled string (`__doc__`) and type annotations dictionary (`__annotations__`) metadata arrays directly from runtime objects.
* **Functional Routing Architecture:** Engineering decoupled higher-order proxy gateways capable of accepting callable objects as operational arguments downstream (`map`, `filter`, `zip`).
* **Functional Memory & Pipeline Optimization:** Utilizing `functools.reduce` for vertical data stream reductions along with the `operator` module (`itemgetter`, `attrgetter`) to eliminate stack frame compilation latency inside MLOps telemetry pipelines.

<h3 align="left"><code>📌 SECTION 7 : SCOPES, CLOSURES, AND DECORATORS (Lectures 97-113) </code>✅</h3>

* **Namespace Resolution Telemetry:** Tracing local, non-local, global, and built-in namespace allocation layers (`LEGB rule`) across variable scopes and `nonlocal` state mutations.
* **Closure State Encapsulation:** Trapping free variables inside private heap memory cells (`__closure__`) to maintain persistent, isolated state across function executions without global namespace pollution.
* **Decorator Proxy Architecture:** Building function wrappers (`@wraps`) to inject cross-cutting telemetry, execution timers (`time.perf_counter`), and parameterized factory settings (`@retry`, `@timed`).
* **In-Memory Caching & Memoization:** Optimizing recursive and compute-heavy pipelines using closure dictionaries and `functools.lru_cache` with bounded `maxsize` eviction policies.
* **Callable Class Wrappers:** Implementing the `__call__` dunder method to transform stateful classes into callable function decorators.

---

<h3 align="left"><code>📌 SECTION 8 : TUPLES AS DATA STRUCTURES AND NAMED TUPLES (Lectures 118-123) </code>✅</h3>

* **Immutable Data Records:** Leveraging tuples as fixed-schema, memory-efficient database rows with positional unpacking (`*_`) and reference-level immutability locks.
* **Named Tuple Class Factories:** Generating lightweight, self-documenting data structures via `collections.namedtuple` for readable dot-notation lookups and `._asdict()` serialization.
* **Immutable State Mutation & Extension:** Updating locked tuple records safely via `._replace()` copies and extending existing schemas dynamically using `._fields` concatenation.

---

<h3 align="left"><code>📌 SECTION 9 : MODULES, PACKAGES AND NAMESPACES (Lectures 129-144) </code>✅</h3>

* **Module Lifecycle & Caching:** Tracing `ModuleType` heap allocation, `sys.modules` singleton caching, `sys.path` resolution order, and local `globals()` namespace binding across import variants.
* **Execution Isolation (`__main__`):** Separating reusable library definitions from script execution entry points using the `if __name__ == "__main__":` runtime guard.
* **Package Architecture & Relative Imports:** Structuring multi-tier packages and nested sub-packages with `__init__.py`, `__path__` inspection, and package-relative resolution (`.` / `..`).

---

---

<h3 align="left"><code> 📌 **SECTION 10 : PYTHON UPDATES (Lectures 145-152) </code>✅</h3>

* **Structural Pattern Matching (`match / case`):** Unpacking sequence shapes and values cleanly without `if/elif` chains, using `case _:` wildcards and union type operators (`int | str`).
* **Dictionary Merging & Safe String Stripping:** Combining configurations via `|` / `|=` (right-hand precedence) and removing exact substrings with `.removeprefix()` / `.removesuffix()` to avoid `.lstrip()` character-set bugs.
* **Assignment Expressions & Signature Locks:** Recognizing walrus operator (`:=`) stream assignments and positional-only (`/`) library parameter separators.

---

<h3 align="left"><code> 📌 **SECTION 11 : EXTRAS & PRODUCTION CLI (Lectures 153-161) </code>✅</h3>

* **Deterministic Execution (`random.seed`):** Locking pseudo-random number generators with fixed seeds (`random.seed(42)`) to ensure reproducible train/test splits, shuffling, and baseline evaluations.
* **Production CLI Tooling (`sys.argv` & `argparse`):** Parsing positional arguments via `sys.argv` and building validated, self-documenting terminal flags (`--epochs`, `--env`) for automated Linux and MLOps scripts.








<!---LeetCode Topics Start-->
# LeetCode Topics
## Array
|  |
| ------- |
| [0001-two-sum](https://github.com/Scarteam1/python-deep-dive-core/tree/master/0001-two-sum) |
## Hash Table
|  |
| ------- |
| [0001-two-sum](https://github.com/Scarteam1/python-deep-dive-core/tree/master/0001-two-sum) |
## Tree
|  |
| ------- |
| [2331-evaluate-boolean-binary-tree](https://github.com/Scarteam1/python-deep-dive-core/tree/master/2331-evaluate-boolean-binary-tree) |
## Depth-First Search
|  |
| ------- |
| [2331-evaluate-boolean-binary-tree](https://github.com/Scarteam1/python-deep-dive-core/tree/master/2331-evaluate-boolean-binary-tree) |
## Binary Tree
|  |
| ------- |
| [2331-evaluate-boolean-binary-tree](https://github.com/Scarteam1/python-deep-dive-core/tree/master/2331-evaluate-boolean-binary-tree) |
<!---LeetCode Topics End-->


 
 
