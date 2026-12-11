# ZERO-TO-SDE-2 MASTER SYLLABUS (FINAL — LOCKED)

**Total Scope:** 7 Subjects | 52 Atomic Units  
**Pass Gate:** 40/50 (80%) per Unit + Cumulative Subject Final Exam before unlocking the next Subject.

---

## Subject 1: Core Python — From Zero to CPython Internals (11 Units)

- **Unit 1.1 — Memory, Objects & Variables:** RAM as numbered lockers, `PyObject` (`value`, `ob_type`, `ob_refcnt`), variables as sticky-note references, `id()`, `type()`, `del`, aliasing, pass-by-object-reference.
- **Unit 1.2 — Primitives, Constants & Mutability:** `int`, `float`, `str`, `bytes` vs. `str` (UTF-8 encoding), `bool`, `None`, constants in Python (`UPPER_CASE` convention, `typing.Final`, `enum.Enum`), mutable vs. immutable types, `==` vs. `is`, `__eq__`, and CPython small-int/string interning.
- **Unit 1.3 — Control Flow, Truthiness & Expressions:** `if`/`elif`/`else`, truthy vs. falsy evaluation, short-circuit logic (`and`/`or`), `for`/`while`, `break`/`continue`/`else` on loops, `enumerate`, `zip`, comprehensions (list/dict/set) and when *not* to use them.
- **Unit 1.4 — Sequences & Safe Copying:** `list` (dynamic array over-allocation) vs. `tuple` internals, slicing & step mechanics, sequence unpacking (`a, *mid, b`), shallow copy vs. deep copy (`copy.copy`, `copy.deepcopy`), nested mutable traps (`t[0] += [1]`).
- **Unit 1.5 — Hash Tables (`dict` & `set`):** Hashing from scratch, how `dict`/`set` achieve $O(1)$ average lookup vs. `list` $O(n)$, hashability rules, hash collisions, dict insertion order, `defaultdict`, `Counter`, `deque` (`collections`).
- **Unit 1.6 — Functions, Arguments & Recursion:** Functions as first-class objects in RAM, positional/keyword/`*args`/`**kwargs`/`/`/`*` signatures, mutable default argument trap (`__defaults__`), recursion from scratch (call stack, stack frames, base case vs. recursive step, `RecursionError` & `sys.getrecursionlimit()`, memoization vs. iterative conversion).
- **Unit 1.7 — Scope, Closures & Functional Tools:** LEGB scope resolution, `global` vs. `nonlocal`, closures & free variables (`__closure__`), loop late-binding bug, `lambda`, `map`/`filter`, `functools.partial`.
- **Unit 1.8 — Decorators:** Writing decorators from scratch, why `@functools.wraps` is mandatory, stacking decorators (execution order), parameterized decorators (3-layer functions), class-based decorators.
- **Unit 1.9 — Iterators, Generators & Caching:** Iterable vs. Iterator (`__iter__`/`__next__`, `StopIteration`), `yield` & generator state suspension, lazy evaluation ($O(1)$ RAM for multi-GB files), `yield from`, `itertools`, `@functools.lru_cache` & argument hashability.
- **Unit 1.10 — Memory Optimization, GC & Modules:** Instance `__dict__` memory cost, `__slots__`, reference counting (`ob_refcnt`), circular references & cyclic garbage collector (`gc` module), modules, packages, `sys.path`, `__name__ == "__main__"`, and circular import fixes.
- **Unit 1.11 — File I/O, Typing & Testing Fundamentals:** Reading/writing files safely, JSON/CSV handling, Python `logging` module (levels, formatters, handlers—never `print` in production), static type hints (`typing`, `TypedDict`, `Protocol`, generics), and `pytest` essentials (assertions, fixtures, `parametrize`, `monkeypatch`/mocking).

---

## Subject 2: Object-Oriented & Defensive Python (8 Units)

- **Unit 2.1 — Classes, Constructors & Lifecycle:** Classes vs. instances, `self`, object construction (`__new__` vs. `__init__`), instance attributes vs. class attributes (shared mutable class-attribute trap), `@classmethod` (alternative constructors) vs. `@staticmethod` vs. instance methods.
- **Unit 2.2 — Encapsulation, Access Modifiers & Destructors:** Public (`x`), Protected convention (`_x`), Private name mangling (`__x` -> `_Class__x`), why Python has no hard compiler privacy, destructors (`__del__`) and why relying on `__del__` breaks with circular references and interpreter shutdown.
- **Unit 2.3 — Essential Dunder Methods & Dataclasses:** `__repr__` vs. `__str__`, `__eq__` and `__hash__` contract, rich comparisons (`__lt__`, `@functools.total_ordering`), container dunders (`__len__`, `__getitem__`, `__bool__`, `__call__`), `@dataclass` (`frozen=True`, `slots=True`, `field(default_factory=...)`).
- **Unit 2.4 — Inheritance, MRO & `super()`:** Single & multiple inheritance, the diamond problem, C3 linearization (`__mro__`), how `super()` dynamically follows MRO (not just the parent class), composition vs. inheritance.
- **Unit 2.5 — Properties, Descriptors & Abstract Contracts:** `@property` (getters, setters, deleters), how the Descriptor protocol (`__get__`, `__set__`, `__set_name__`) powers `@property` and methods under the hood, enforcing interfaces with `abc.ABC` and `@abstractmethod`.
- **Unit 2.6 — Context Managers:** The `with` protocol (`__enter__`, `__exit__`), exception suppression via returning `True` vs. `False`/`None`, `@contextlib.contextmanager`, `ExitStack`.
- **Unit 2.7 — Defensive Error Handling:** Exception hierarchy (`BaseException` vs. `Exception`), `try`/`except`/`else`/`finally`, designing domain-specific custom exceptions, exception chaining (`raise AppError(...) from e` vs. `from None`).
- **Unit 2.8 — Clean Design Principles (SOLID in Python):** Applying Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, and Dependency Injection practically in Python/Django codebases (without Java-style over-engineering).

---

## Subject 3: Concurrency & How Computers Multitask (5 Units)

- **Unit 3.1 — OS Processes, Threads & The GIL:** CPU-bound vs. I/O-bound workloads, processes vs. threads (shared vs. isolated memory), what CPython's GIL locks (bytecode execution) vs. releases (I/O syscalls and C extensions).
- **Unit 3.2 — Multithreading Safety:** `threading.Thread`, shared-memory race conditions, synchronization (`Lock`, `RLock`, `Semaphore`, `Event`), thread-local storage, and how deadlocks happen and are prevented.
- **Unit 3.3 — Multiprocessing:** True multi-core parallelism with separate GILs, `multiprocessing.Process` & `Pool`, IPC (`Queue`, `Pipe`, shared memory), `fork` vs. `spawn`, and serialization (`pickle`) overhead.
- **Unit 3.4 — `asyncio` Internals:** Single-threaded event loop, coroutines (`async`/`await`), tasks & cooperative yielding, blocking-the-event-loop traps (`time.sleep`, sync `requests`, sync DB drivers), `asyncio.gather`, `TaskGroup`, and timeouts/cancellation.
- **Unit 3.5 — Concurrency Architecture Matrix:** Choosing cleanly between `ThreadPoolExecutor`, `ProcessPoolExecutor`, `asyncio`, and background task queues (Celery) for real backend systems.

---

## Subject 4: Relational Databases, SQL & PostgreSQL Internals (6 Units)

- **Unit 4.1 — Relational Design & Normalization:** Tables, primary/foreign/composite/surrogate keys, referential integrity (`ON DELETE CASCADE`/`PROTECT`/`SET NULL`), Database Normalization (1NF, 2NF, 3NF, BCNF) step-by-step, and when intentional denormalization is justified at scale.
- **Unit 4.2 — Core & Advanced SQL Mastery:** `INNER`, `LEFT`, `RIGHT`, `FULL`, `CROSS`, and self JOINs; `WHERE` vs. `HAVING`; `GROUP BY`; `UNION` vs. `UNION ALL`; Common Table Expressions (CTEs); and Window Functions (`ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`/`LEAD`, `PARTITION BY`).
- **Unit 4.3 — Indexing & Query Execution Plans:** How PostgreSQL stores rows (heap pages), B-Tree indexes, composite indexes & the leftmost-prefix rule, covering indexes (`INCLUDE`), partial indexes, GIN/Hash indexes, and reading `EXPLAIN (ANALYZE, BUFFERS)` (Seq Scan vs. Index Scan vs. Bitmap Scan).
- **Unit 4.4 — ACID & Isolation Levels:** Atomicity, Consistency, Isolation, Durability; read anomalies (dirty read, non-repeatable read, phantom read, lost update); PostgreSQL MVCC (Multi-Version Concurrency Control) and how `READ COMMITTED`, `REPEATABLE READ`, and `SERIALIZABLE` behave.
- **Unit 4.5 — Locking & Deadlocks in PostgreSQL:** Row-level locks (`FOR UPDATE`, `FOR SHARE`, `NOWAIT`, `SKIP LOCKED`), table locks during `ALTER TABLE` migrations, optimistic locking (version columns) vs. pessimistic locking, and deadlock prevention via consistent lock ordering.
- **Unit 4.6 — Connection Pooling & Scaling Basics:** Why PostgreSQL connections are expensive, connection pooling (`PgBouncer` transaction vs. session pooling), read replicas, and replication lag traps.

---

## Subject 5: Django Core, Models & ORM Mastery (8 Units)

- **Unit 5.1 — Django Architecture & Request Lifecycle:** Project vs. App layout, MVT architecture, URL routing & path converters, settings management (`DEBUG`, env vars, split settings), WSGI vs. ASGI entrypoints.
- **Unit 5.2 — Models, Fields & Relationships:** Field types & indexes (`db_index`, `null` vs. `blank`), `ForeignKey`, `OneToOneField`, `ManyToManyField` (and explicit `through` models), `related_name` & `related_query_name`, `Meta` options, and Model Inheritance (Abstract base classes, Multi-table inheritance cost, Proxy models).
- **Unit 5.3 — Migrations & Zero-Downtime Schema Changes:** How Django tracks migration graphs, `makemigrations` vs. `migrate`, writing custom Data Migrations (`RunPython`), squashing migrations, and avoiding production table locks (adding nullable columns before backfilling/constraints).
- **Unit 5.4 — Custom Managers, QuerySets & Lazy Evaluation:** When QuerySets actually hit the DB (iteration, slicing, `len()`, `bool()`, `list()`), QuerySet caching, writing reusable Custom Managers & chainable Custom QuerySets (`as_manager()`), soft-delete manager traps.
- **Unit 5.5 — Killing $N+1$ & Field Optimization:** `select_related` (SQL JOIN) vs. `prefetch_related` (2 queries + Python join), custom `Prefetch(queryset=...)` with `.only()`, `.only()` vs. `.defer()` (and the hidden extra-query trap), `.values()`, `.values_list()`, and `.iterator()` for low-RAM streaming.
- **Unit 5.6 — Advanced ORM Queries & Bulk Operations:** Atomic updates with `F()`, complex filters with `Q()`, conditional SQL with `Case`/`When`, `annotate()` vs. `aggregate()` (filtered `Count(..., filter=Q(...))` trap), `Subquery`, `OuterRef`, `Exists`, `Window`, `bulk_create`, `bulk_update`, and safe parameterized `raw()` / `connection.cursor()`.
- **Unit 5.7 — Transactions, Savepoints & Locking in Django:** `transaction.atomic()`, `ATOMIC_REQUESTS` trade-offs, PostgreSQL savepoints & fixing `IntegrityError` -> `TransactionManagementError` with nested `atomic()`, `select_for_update(nowait/skip_locked)`, and `UniqueConstraint(condition=Q(...))` + `CheckConstraint`.
- **Unit 5.8 — Signals, Middleware & Async Django:** Middleware onion order (request top-down, response bottom-up), `post_save`/`pre_save`/`m2m_changed` signals and why `update()`/`bulk_create()` bypass them, `transaction.on_commit()` for safe Celery dispatch, async views, `sync_to_async`, and sync-middleware thread-hop penalties.

---

## Subject 6: Django REST Framework (DRF) & Production Engineering (9 Units)

- **Unit 6.1 — REST Design & DRF Request Pipeline:** RESTful resource design, HTTP methods & idempotency (`PUT` vs. `PATCH` vs. `POST`), status codes, and DRF's exact execution pipeline (Authentication -> Permissions -> Throttling -> View -> Renderer).
- **Unit 6.2 — Serializers Deep Dive:** `Serializer` vs. `ModelSerializer`, nested & writable nested serializers, `read_only`/`write_only`/source fields, `to_internal_value` vs. `to_representation`, validation lifecycle (`validate_<field>` -> `validate`), `PATCH` partial-update `KeyError` fix (`getattr(self.instance, ...)`), `SerializerMethodField` $N+1$ trap, and passing `context`.
- **Unit 6.3 — Views, ViewSets, Routers & Custom Actions:** `APIView` vs. `GenericAPIView` + Mixins vs. `ViewSet` vs. `ModelViewSet`, overriding `get_queryset()` and `get_serializer_class()`, `DefaultRouter` vs. `SimpleRouter`, and `@action(detail=True/False, methods=[...], url_path=...)` with custom per-action permissions/serializers.
- **Unit 6.4 — Authentication Methods (Complete):** How DRF sets `request.user` and `request.auth`; `SessionAuthentication` (CSRF rules), `BasicAuthentication`, `TokenAuthentication`, JWT (`SimpleJWT`: access/refresh tokens, rotation, blacklisting, stateless trade-offs), OAuth2 / API Keys, and writing a Custom `BaseAuthentication` class.
- **Unit 6.5 — Permissions & RBAC (Complete):** Built-in permissions (`IsAuthenticated`, `IsAdminUser`, `DjangoModelPermissions`), view-level `has_permission()` vs. object-level `has_object_permission()` (and why `get_object()` must run for object permissions to fire), composing permissions (`&`, `|`, `~`), writing Custom `BasePermission` classes, and scalable Role-Based Access Control (RBAC).
- **Unit 6.6 — Filtering, Searching, Ordering & Pagination:** `django-filter` (`FilterSet`, custom `method=` filters), `SearchFilter`, `OrderingFilter`, writing a Custom `BaseFilterBackend`, `PageNumberPagination` (`OFFSET` collapse at millions of rows) vs. `LimitOffsetPagination` vs. `CursorPagination`.
- **Unit 6.7 — Throttling, Versioning, Errors & API Testing:** Built-in & custom `BaseThrottle` (Scoped, User, Anon, Redis-backed rate limits), API versioning strategies, custom DRF exception handlers (consistent error envelopes), OpenAPI docs (`drf-spectacular`), and testing APIs with `APIClient` + `assertNumQueries`.
- **Unit 6.8 — Caching, Celery & Timezones in Production:** Redis caching (`django-redis`), cache-aside vs. invalidation strategies, mitigating cache stampede (thundering herd), Celery architecture (broker vs. result backend, `acks_late`, idempotent tasks, exponential retries, dead-letter queues), `USE_TZ=True` UTC storage & Celery Beat timezone traps.
- **Unit 6.9 — Backend Security, Observability & Deployment:** ORM relation filter injection (`Model.objects.filter(**user_json)`), `ALLOWED_HOSTS` host-header poisoning, CSRF/XSS/CORS/SQLi, secure password hashing, structured JSON logging, query profiling (`django-debug-toolbar` / `django-silk`), and production serving architecture (Nginx -> Gunicorn/Uvicorn -> Django -> PostgreSQL/Redis).

---

## Subject 7: DSA Patterns & System Design *(LOCKED Until Subjects 1–6 Pass)* (5 Units)

- **Unit 7.1 — Arrays, Hashing & Linear Patterns:** Two Pointers, Sliding Window, Prefix Sum, Hash Maps, Monotonic Stack.
- **Unit 7.2 — Search, Sorting & Linked Lists:** Binary Search (including search-on-answer), Sorting trade-offs, Linked Lists (fast/slow pointers, reversal, LRU Cache).
- **Unit 7.3 — Trees, Heaps & Graphs:** Binary Trees & BSTs (DFS/BFS), Heaps / Priority Queues, Graphs (BFS/DFS, Topological Sort, Dijkstra, Union-Find).
- **Unit 7.4 — Backtracking & Dynamic Programming:** Recursion trees, Backtracking, 1D/2D Memoization and Tabulation.
- **Unit 7.5 — Backend System Design:** Capacity estimation, load balancing, caching, message queues, rate limiters, idempotent payment systems, sharding, and designing real backend systems end-to-end.