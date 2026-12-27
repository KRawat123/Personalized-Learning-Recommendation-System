"""Script to build the comprehensive learning_database.json for all 12 subjects across 3 levels.
"""
import json
import os

DATABASE = {
    "Python": {
        "beginner": {
            "concepts": ["Variables & Data Types", "Conditionals (if-else)", "Loops (for, while)", "Lists & Dictionaries", "Basic Functions"],
            "videos": [
                {"title": "Python Programming for Beginners - Full Course", "url": "https://www.youtube.com/watch?v=rfscVS0vtbw", "type": "video", "duration": "4h 26m"},
                {"title": "Python Variables and Control Flow in 15 Minutes", "url": "https://www.youtube.com/watch?v=kqtD5dpn9C8", "type": "video", "duration": "15m"}
            ],
            "notes": [
                {"title": "Official Python Beginner's Tutorial", "url": "https://docs.python.org/3/tutorial/introduction.html", "type": "notes", "summary": "Core syntax, variables, lists and control flow structures."},
                {"title": "Python Cheatsheet: Basics & Syntax", "url": "https://www.pythoncheatsheet.org/cheatsheet/basics", "type": "pdf", "summary": "Quick lookup for data types, indexing, and loops."}
            ],
            "project": "Simple CLI Calculator & Currency Converter with user input and loops.",
            "quiz": [
                {
                    "question": "Which of the following data types is immutable in Python?",
                    "options": ["List", "Dictionary", "Tuple", "Set"],
                    "answer": "Tuple",
                    "topic": "Data Types",
                    "explanation": "Tuples cannot be modified after creation, making them immutable."
                },
                {
                    "question": "What is the output of 'print(type(5 / 2))' in Python 3?",
                    "options": ["<class 'int'>", "<class 'float'>", "<class 'double'>", "<class 'number'>"],
                    "answer": "<class 'float'>",
                    "topic": "Operators & Types",
                    "explanation": "In Python 3, the single slash '/' performs true floating-point division."
                },
                {
                    "question": "Which keyword is used to define a function in Python?",
                    "options": ["func", "function", "def", "define"],
                    "answer": "def",
                    "topic": "Functions",
                    "explanation": "Functions are defined using the 'def' keyword followed by the function name."
                },
                {
                    "question": "How do you start a while loop that runs indefinitely until broken?",
                    "options": ["while loop:", "while True:", "loop while 1:", "while (always):"],
                    "answer": "while True:",
                    "topic": "Loops",
                    "explanation": "'while True:' sets an infinite loop condition that can be exited with a break statement."
                },
                {
                    "question": "Which method is used to add an item to the end of a list?",
                    "options": ["add()", "insert()", "append()", "extend()"],
                    "answer": "append()",
                    "topic": "Lists",
                    "explanation": "The append() method adds a single element to the end of an existing list."
                }
            ]
        },
        "intermediate": {
            "concepts": ["Object-Oriented Programming (Classes & Inheritance)", "File Handling (I/O)", "Exception Handling (try-except)", "List Comprehensions", "Modules & Virtual Environments"],
            "videos": [
                {"title": "Python OOP Tutorial: Classes and Objects", "url": "https://www.youtube.com/watch?v=ZDa-Z5JzLYM", "type": "video", "duration": "43m"},
                {"title": "Python Exception Handling and File Operations", "url": "https://www.youtube.com/watch?v=NIWwJbo-9_8", "type": "video", "duration": "28m"}
            ],
            "notes": [
                {"title": "Real Python: OOP in Python 3", "url": "https://realpython.com/python3-object-oriented-programming/", "type": "notes", "summary": "Comprehensive guide to classes, instances, and inheritance."},
                {"title": "Python Exception Handling Guide", "url": "https://docs.python.org/3/tutorial/errors.html", "type": "notes", "summary": "Handling exceptions and raising custom exceptions."}
            ],
            "project": "Personal Expense Tracker with JSON persistence, class models, and budget alerts.",
            "quiz": [
                {
                    "question": "What is the purpose of the '__init__' method in a Python class?",
                    "options": ["Destroys an object", "Initializes object attributes upon instantiation", "Defines class static properties", "Imports external modules"],
                    "answer": "Initializes object attributes upon instantiation",
                    "topic": "OOP",
                    "explanation": "'__init__' is the constructor method automatically executed when an instance of a class is created."
                },
                {
                    "question": "Which statement correctly handles potential runtime errors in Python?",
                    "options": ["try ... except", "catch ... throw", "do ... rescue", "error ... handle"],
                    "answer": "try ... except",
                    "topic": "Exception Handling",
                    "explanation": "Python uses try-except blocks to catch and handle exceptions gracefully."
                },
                {
                    "question": "What is the result of the list comprehension: [x * 2 for x in range(4)]?",
                    "options": ["[0, 2, 4, 6]", "[2, 4, 6, 8]", "[0, 1, 2, 3]", "[1, 2, 3, 4]"],
                    "answer": "[0, 2, 4, 6]",
                    "topic": "List Comprehensions",
                    "explanation": "range(4) produces 0, 1, 2, 3. Multiplying each by 2 yields [0, 2, 4, 6]."
                },
                {
                    "question": "Which built-in context manager ensures files are automatically closed?",
                    "options": ["with open(...) as f:", "open(...) as f:", "using file(...):", "file.open(...) try:"],
                    "answer": "with open(...) as f:",
                    "topic": "File Handling",
                    "explanation": "The 'with' statement creates a context manager that safely cleans up resources and closes files."
                },
                {
                    "question": "What does the 'super()' function do in an inherited class?",
                    "options": ["Creates a static singleton", "Calls methods from the parent/superclass", "Bypasses method override", "Deletes subclass attributes"],
                    "answer": "Calls methods from the parent/superclass",
                    "topic": "Inheritance",
                    "explanation": "super() returns a proxy object that allows delegation of method calls to a parent class."
                }
            ]
        },
        "advanced": {
            "concepts": ["Decorators & Closures", "Generators & Iterators", "Concurrency (asyncio, Threading, Multiprocessing)", "Metaclasses", "REST API Development (FastAPI/Flask)"],
            "videos": [
                {"title": "Python Decorators in 15 Minutes", "url": "https://www.youtube.com/watch?v=FsAPt_9Bf3U", "type": "video", "duration": "16m"},
                {"title": "Asyncio in Python - Complete Guide", "url": "https://www.youtube.com/watch?v=t5Bo1Je9EmE", "type": "video", "duration": "45m"}
            ],
            "notes": [
                {"title": "Python Concurrency & AsyncIO Deep Dive", "url": "https://realpython.com/async-io-python/", "type": "notes", "summary": "Asynchronous programming model, coroutines, and event loops."},
                {"title": "Python Generators and Memory Optimization", "url": "https://docs.python.org/3/howto/functional.html", "type": "pdf", "summary": "Yielding values lazily for high-performance memory management."}
            ],
            "project": "Asynchronous High-Throughput Web Scraper & REST API microservice with FastAPI and AsyncIO.",
            "quiz": [
                {
                    "question": "What does a generator function return when called?",
                    "options": ["A static list", "A generator iterator object", "The final return statement value", "A boolean confirmation"],
                    "answer": "A generator iterator object",
                    "topic": "Generators",
                    "explanation": "Functions containing 'yield' return a generator object that produces items lazily on demand."
                },
                {
                    "question": "What is the primary role of Python's Global Interpreter Lock (GIL)?",
                    "options": ["Encrypts bytecode for security", "Ensures only one thread executes Python bytecode at a time in CPython", "Accelerates GPU compute tasks", "Manages database connections"],
                    "answer": "Ensures only one thread executes Python bytecode at a time in CPython",
                    "topic": "Concurrency",
                    "explanation": "The GIL is a mutex in CPython that prevents multiple native threads from executing Python bytecodes concurrently."
                },
                {
                    "question": "How is a decorator syntax applied to a function in Python?",
                    "options": ["@decorator_name above function definition", "#decorator_name before calling", "&apply(decorator_name)", "decorator(fn) inside header"],
                    "answer": "@decorator_name above function definition",
                    "topic": "Decorators",
                    "explanation": "The '@' symbol placed right above a function definition denotes decorator application."
                },
                {
                    "question": "In asyncio, which keyword suspends execution of a coroutine until the awaited task completes?",
                    "options": ["wait", "yield", "await", "defer"],
                    "answer": "await",
                    "topic": "AsyncIO",
                    "explanation": "'await' pauses the execution of the enclosing coroutine until the awaitable object completes."
                },
                {
                    "question": "What is a metaclass in Python?",
                    "options": ["A class that defines how other classes behave and are instantiated", "A built-in data type for JSON", "A library for mathematical calculations", "A security sandbox for executing bytecode"],
                    "answer": "A class that defines how other classes behave and are instantiated",
                    "topic": "Metaclasses",
                    "explanation": "Just as an object is an instance of a class, a class itself is an instance of a metaclass (defaulting to 'type')."
                }
            ]
        }
    },

    "Java": {
        "beginner": {
            "concepts": ["Java Syntax & JVM Architecture", "Primitive Types & Operators", "Control Statements (if, switch)", "Loops (for, while, do-while)", "Arrays & Strings"],
            "videos": [
                {"title": "Java Tutorial for Beginners", "url": "https://www.youtube.com/watch?v=eIrMbAQSU34", "type": "video", "duration": "2h 30m"},
                {"title": "How Java Works: JVM, JRE, JDK Explained", "url": "https://www.youtube.com/watch?v=b4O6B_oZ_gI", "type": "video", "duration": "12m"}
            ],
            "notes": [
                {"title": "Oracle Java Documentation - Basics", "url": "https://docs.oracle.com/javase/tutorial/java/nutsandbolts/", "type": "notes", "summary": "Variables, expressions, statements, and blocks in Java."},
                {"title": "Java Core Cheatsheet", "url": "https://introcs.cs.princeton.edu/java/11cheatsheet/", "type": "pdf", "summary": "Syntax, arrays, loops, and standard library methods."}
            ],
            "project": "Student Grade Management Console Application with array manipulation and report generation.",
            "quiz": [
                {
                    "question": "What is the extension of a compiled Java class file?",
                    "options": [".java", ".class", ".jvm", ".exe"],
                    "answer": ".class",
                    "topic": "JVM Architecture",
                    "explanation": "The Java compiler (javac) converts .java source code into .class bytecode files."
                },
                {
                    "question": "Which primitive data type is used to store true or false values in Java?",
                    "options": ["bool", "boolean", "BooleanType", "bit"],
                    "answer": "boolean",
                    "topic": "Data Types",
                    "explanation": "'boolean' is the primitive type in Java representing true or false."
                },
                {
                    "question": "Which component of the Java platform is responsible for executing compiled bytecode?",
                    "options": ["JDK", "JVM", "JRE compiler", "Javadoc"],
                    "answer": "JVM",
                    "topic": "Architecture",
                    "explanation": "The Java Virtual Machine (JVM) interprets and executes the portable bytecode on the host OS."
                },
                {
                    "question": "What is the index of the first element in a Java array?",
                    "options": ["-1", "0", "1", "Depends on array type"],
                    "answer": "0",
                    "topic": "Arrays",
                    "explanation": "Java arrays are zero-indexed, meaning the first element is at index 0."
                },
                {
                    "question": "Which keyword is used to prevent a variable from being reassigned in Java?",
                    "options": ["const", "immutable", "final", "static"],
                    "answer": "final",
                    "topic": "Keywords",
                    "explanation": "A 'final' variable can only be initialized once and cannot be reassigned."
                }
            ]
        },
        "intermediate": {
            "concepts": ["OOP Principles (Encapsulation, Polymorphism)", "Abstract Classes & Interfaces", "Java Collections Framework (List, Set, Map)", "Generics & Exception Handling", "File I/O & Serialization"],
            "videos": [
                {"title": "Java Collections Framework Full Tutorial", "url": "https://www.youtube.com/watch?v=rzA7UJ-hQn4", "type": "video", "duration": "1h 15m"},
                {"title": "Interfaces and Abstract Classes in Java", "url": "https://www.youtube.com/watch?v=5j4_f4wKffg", "type": "video", "duration": "22m"}
            ],
            "notes": [
                {"title": "Oracle Guide to Java Collections", "url": "https://docs.oracle.com/javase/tutorial/collections/", "type": "notes", "summary": "ArrayList, HashSet, HashMap, and sorting interfaces."},
                {"title": "Java Generics and Polymorphism", "url": "https://www.geeksforgeeks.org/generics-in-java/", "type": "notes", "summary": "Type parameters, bounded types, and runtime safety."}
            ],
            "project": "Bank Account & Transaction Simulator using Collections (HashMap/ArrayList) and custom checked exceptions.",
            "quiz": [
                {
                    "question": "Which interface in the Java Collections Framework does not allow duplicate elements?",
                    "options": ["List", "Set", "Queue", "Vector"],
                    "answer": "Set",
                    "topic": "Collections",
                    "explanation": "A Set is a collection that contains no duplicate elements (e.g., HashSet, TreeSet)."
                },
                {
                    "question": "Which keyword is used by a class to implement an interface?",
                    "options": ["extends", "implements", "inherits", "interface"],
                    "answer": "implements",
                    "topic": "Interfaces",
                    "explanation": "Classes use 'implements' to declare that they satisfy one or more interfaces."
                },
                {
                    "question": "What is the difference between ArrayList and LinkedList in terms of element access?",
                    "options": ["ArrayList is O(1) random access; LinkedList is O(n)", "LinkedList is O(1) random access; ArrayList is O(n)", "Both have O(1) access", "Both have O(log n) access"],
                    "answer": "ArrayList is O(1) random access; LinkedList is O(n)",
                    "topic": "Collections Performance",
                    "explanation": "ArrayList is backed by a contiguous array giving O(1) index lookups, whereas LinkedList requires traversing nodes."
                },
                {
                    "question": "Can an abstract class in Java have constructors?",
                    "options": ["No, abstract classes cannot have constructors", "Yes, invoked when a concrete subclass is instantiated", "Only private constructors", "Only static constructors"],
                    "answer": "Yes, invoked when a concrete subclass is instantiated",
                    "topic": "OOP",
                    "explanation": "Abstract classes have constructors called via super() during subclass initialization."
                },
                {
                    "question": "Which exception class is the superclass of all checked exceptions in Java?",
                    "options": ["RuntimeException", "Throwable", "Exception", "Error"],
                    "answer": "Exception",
                    "topic": "Exception Handling",
                    "explanation": "Checked exceptions inherit from java.lang.Exception (excluding subclasses of RuntimeException)."
                }
            ]
        },
        "advanced": {
            "concepts": ["Multithreading & Concurrency (ExecutorService, Locks)", "Java Streams API & Lambdas", "JVM Memory Model & Garbage Collection tuning", "Spring Boot Framework basics", "Reflection API & Annotations"],
            "videos": [
                {"title": "Java Streams and Lambdas in 1 Hour", "url": "https://www.youtube.com/watch?v=t1-YZ6bF-g0", "type": "video", "duration": "55m"},
                {"title": "Java Multithreading and Concurrency Masterclass", "url": "https://www.youtube.com/watch?v=L953K_zR0nE", "type": "video", "duration": "1h 10m"}
            ],
            "notes": [
                {"title": "Java Concurrency in Practice Summary", "url": "https://docs.oracle.com/javase/tutorial/essential/concurrency/", "type": "notes", "summary": "Synchronization, volatile variables, deadlocks, and concurrent data structures."},
                {"title": "Spring Boot RESTful Web Services", "url": "https://spring.io/guides/gs/rest-service/", "type": "notes", "summary": "Building enterprise-ready backend REST microservices."}
            ],
            "project": "Multi-threaded Web Crawler and Spring Boot REST API with In-Memory Caching.",
            "quiz": [
                {
                    "question": "What is the primary benefit of the Java Streams API introduced in Java 8?",
                    "options": ["Manual memory deallocation", "Declarative, functional-style data processing on collections", "Faster file compression", "Direct hardware CPU access"],
                    "answer": "Declarative, functional-style data processing on collections",
                    "topic": "Streams API",
                    "explanation": "Streams allow functional pipelines (filter, map, reduce) and easy parallelization."
                },
                {
                    "question": "What does the 'volatile' keyword ensure in Java multithreading?",
                    "options": ["Prevents deadlocks completely", "Guarantees visibility of changes to variables across threads", "Locks the object exclusively", "Increases thread priority"],
                    "answer": "Guarantees visibility of changes to variables across threads",
                    "topic": "Concurrency",
                    "explanation": "'volatile' ensures writes to a variable are flushed to main memory and reads always fetch the latest value."
                },
                {
                    "question": "Which JVM memory area holds objects created with the 'new' keyword?",
                    "options": ["Call Stack", "Heap Memory", "Method Area", "Program Counter Register"],
                    "answer": "Heap Memory",
                    "topic": "JVM Memory",
                    "explanation": "All Java objects are allocated dynamically on the Garbage Collected Heap."
                },
                {
                    "question": "Which thread pool implementation from java.util.concurrent executes submitted tasks asynchronously?",
                    "options": ["ThreadPoolExecutor / ExecutorService", "ThreadStackQueue", "SyncScheduler", "NativeForkPool"],
                    "answer": "ThreadPoolExecutor / ExecutorService",
                    "topic": "Concurrency",
                    "explanation": "ExecutorService provides managed pools of worker threads to decouple task execution from thread management."
                },
                {
                    "question": "Which Spring Boot annotation designates a class as a REST endpoint controller?",
                    "options": ["@Controller", "@RestController", "@Endpoint", "@Service"],
                    "answer": "@RestController",
                    "topic": "Spring Boot",
                    "explanation": "@RestController combines @Controller and @ResponseBody, automatically serializing response bodies to JSON."
                }
            ]
        }
    },

    "C++": {
        "beginner": {
            "concepts": ["Basic Syntax, I/O (cin, cout)", "Data Types, Modifiers & Scope", "Control Structures (if, switch)", "Loops (for, while)", "Functions & Pass by Value/Reference"],
            "videos": [
                {"title": "C++ Programming Full Course for Beginners", "url": "https://www.youtube.com/watch?v=vLnPwxZdW4Y", "type": "video", "duration": "4h 01m"},
                {"title": "Pointers and Memory in C++ for Beginners", "url": "https://www.youtube.com/watch?v=2ybLD6_2gKM", "type": "video", "duration": "25m"}
            ],
            "notes": [
                {"title": "cplusplus.com - C++ Language Tutorial", "url": "https://cplusplus.com/doc/tutorial/", "type": "notes", "summary": "Core syntax, variables, statements, and fundamental functions."},
                {"title": "LearnCpp: Functions and References", "url": "https://www.learncpp.com/cpp-tutorial/pass-by-lvalue-reference/", "type": "notes", "summary": "Passing variables by value versus by reference in C++."}
            ],
            "project": "Console-based Inventory Billing and Receipt Generator in C++.",
            "quiz": [
                {
                    "question": "Which header file is required for standard input/output operations in C++?",
                    "options": ["<stdio.h>", "<iostream>", "<stdlib.h>", "<stream>"],
                    "answer": "<iostream>",
                    "topic": "Standard I/O",
                    "explanation": "<iostream> defines cin, cout, cerr, and clog streams in modern C++."
                },
                {
                    "question": "What is the operator used to get the memory address of a variable?",
                    "options": ["*", "&", "->", "@"],
                    "answer": "&",
                    "topic": "Pointers & References",
                    "explanation": "The address-of operator '&' returns the memory address of its operand."
                },
                {
                    "question": "How do you pass a variable by reference in a C++ function signature?",
                    "options": ["void func(int &x)", "void func(ref int x)", "void func(int *x)", "void func(int x&)"],
                    "answer": "void func(int &x)",
                    "topic": "Functions",
                    "explanation": "Using '&' after the type in the parameter list passes the argument by reference."
                },
                {
                    "question": "What happens if a non-void function in C++ reaches its end without a return statement?",
                    "options": ["Returns 0 automatically", "Undefined behavior (except for main)", "Compiler throws an instant error always", "Throws a runtime exception"],
                    "answer": "Undefined behavior (except for main)",
                    "topic": "Functions",
                    "explanation": "Reaching the end of a value-returning function without a return statement triggers undefined behavior in C++ (except main which defaults to return 0)."
                },
                {
                    "question": "Which keyword specifies that a variable value cannot be modified after definition?",
                    "options": ["static", "const", "fixed", "lock"],
                    "answer": "const",
                    "topic": "Keywords",
                    "explanation": "'const' creates read-only variables and prevents accidental modifications."
                }
            ]
        },
        "intermediate": {
            "concepts": ["Pointers & Dynamic Memory (new/delete)", "OOP (Constructors, Destructors, Inheritance)", "Operator Overloading & Friends", "Standard Template Library (vector, map, set)", "File Streams (fstream)"],
            "videos": [
                {"title": "C++ STL Masterclass: Vectors, Sets, Maps", "url": "https://www.youtube.com/watch?v=g-1Cn3ccwXY", "type": "video", "duration": "1h 05m"},
                {"title": "Pointers and Dynamic Memory in C++", "url": "https://www.youtube.com/watch?v=_8-ht2AKyH4", "type": "video", "duration": "42m"}
            ],
            "notes": [
                {"title": "LearnCpp: Classes and Object-Oriented C++", "url": "https://www.learncpp.com/cpp-tutorial/welcome-to-object-oriented-programming/", "type": "notes", "summary": "Deep dive into constructors, member functions, and encapsulation."},
                {"title": "C++ STL Containers Cheatsheet", "url": "https://en.cppreference.com/w/cpp/container", "type": "notes", "summary": "Time complexity and usage of std::vector, std::unordered_map, and std::deque."}
            ],
            "project": "Custom Dynamic Matrix Math Library with operator overloading (+, *, ==) and memory safety.",
            "quiz": [
                {
                    "question": "Which operators are used to allocate and deallocate heap memory in C++?",
                    "options": ["malloc and free", "new and delete", "create and destroy", "alloc and dealloc"],
                    "answer": "new and delete",
                    "topic": "Dynamic Memory",
                    "explanation": "'new' allocates memory on the heap and invokes constructors; 'delete' frees memory and calls destructors."
                },
                {
                    "question": "What is the member function in std::vector that dynamically appends an item to the end?",
                    "options": ["push_back()", "append()", "add()", "insert_end()"],
                    "answer": "push_back()",
                    "topic": "STL Vector",
                    "explanation": "std::vector::push_back() appends a new element to the back of the vector, resizing if capacity is exceeded."
                },
                {
                    "question": "What is a virtual destructor needed for in C++?",
                    "options": ["To speed up memory allocation", "To ensure proper cleanup of derived class objects through a base pointer", "To prevent class inheritance", "To enable multiple inheritance"],
                    "answer": "To ensure proper cleanup of derived class objects through a base pointer",
                    "topic": "Polymorphism",
                    "explanation": "If a base class pointer deletes a derived class object, a virtual destructor ensures the derived destructor runs first."
                },
                {
                    "question": "What is the average lookup time complexity for std::unordered_map?",
                    "options": ["O(1)", "O(log n)", "O(n)", "O(n^2)"],
                    "answer": "O(1)",
                    "topic": "STL Map",
                    "explanation": "std::unordered_map uses a hash table providing average O(1) constant time complexity for key lookups."
                },
                {
                    "question": "What does RAII stand for in modern C++ idiom?",
                    "options": ["Resource Allocation Is Initialization", "Runtime Application Interface Infrastructure", "Rapid Access Internal Iterator", "Realtime Asynchronous Input Integration"],
                    "answer": "Resource Allocation Is Initialization",
                    "topic": "C++ Idioms",
                    "explanation": "RAII ties resource lifecycle (memory, file handles, sockets) to object lifetime, preventing leaks automatically."
                }
            ]
        },
        "advanced": {
            "concepts": ["Smart Pointers (unique_ptr, shared_ptr, weak_ptr)", "Move Semantics & Rvalue References (std::move)", "Templates & Metaprogramming", "Modern C++ (C++17/C++20: Concepts, Ranges)", "Concurrency & Threading (std::thread, mutex, condition_variable)"],
            "videos": [
                {"title": "Smart Pointers in C++ (unique_ptr, shared_ptr)", "url": "https://www.youtube.com/watch?v=UOB7-B2MfwA", "type": "video", "duration": "25m"},
                {"title": "Move Semantics and Rvalue References Explained", "url": "https://www.youtube.com/watch?v=ehMg6zvXuLk", "type": "video", "duration": "35m"}
            ],
            "notes": [
                {"title": "Modern C++ Guidelines - Smart Pointers", "url": "https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rsmart-smart-pointers", "type": "notes", "summary": "Best practices for avoiding raw pointers and memory ownership traps."},
                {"title": "C++ Move Semantics Guide", "url": "https://en.cppreference.com/w/cpp/utility/move", "type": "pdf", "summary": "Transferring ownership of heap resources without costly deep copies."}
            ],
            "project": "High-Performance Thread-Safe Memory Pool Allocator and Task Scheduler in C++20.",
            "quiz": [
                {
                    "question": "Which smart pointer represents exclusive ownership of a dynamically allocated resource?",
                    "options": ["std::shared_ptr", "std::unique_ptr", "std::weak_ptr", "std::auto_ptr"],
                    "answer": "std::unique_ptr",
                    "topic": "Smart Pointers",
                    "explanation": "std::unique_ptr owns and manages another object through a pointer and disposes of that object when the unique_ptr goes out of scope. It cannot be copied, only moved."
                },
                {
                    "question": "What does std::move actually do?",
                    "options": ["Physically moves bits in memory", "Unconditionally casts its argument to an rvalue reference", "Deletes the original object", "Allocates a new heap buffer"],
                    "answer": "Unconditionally casts its argument to an rvalue reference",
                    "topic": "Move Semantics",
                    "explanation": "std::move does not move anything itself; it simply performs a static_cast to an rvalue reference (T&&) allowing move constructors to execute."
                },
                {
                    "question": "What problem does std::weak_ptr solve when using std::shared_ptr?",
                    "options": ["Prevents cyclic reference memory leaks", "Spawns worker threads faster", "Reduces cache misses", "Replaces standard pointers entirely"],
                    "answer": "Prevents cyclic reference memory leaks",
                    "topic": "Smart Pointers",
                    "explanation": "std::weak_ptr holds a non-owning reference to an object managed by shared_ptr, breaking circular dependencies."
                },
                {
                    "question": "What is a 'Concept' introduced in C++20?",
                    "options": ["A tool for graphic rendering", "A named compile-time predicate that constrains template arguments", "A replacement for classes", "A thread synchronization primitive"],
                    "answer": "A named compile-time predicate that constrains template arguments",
                    "topic": "Modern C++",
                    "explanation": "C++20 Concepts enforce requirements on template parameters, giving clearer compiler errors when constraints are violated."
                },
                {
                    "question": "Which RAII wrapper is recommended for locking a std::mutex safely?",
                    "options": ["std::lock_guard or std::unique_lock", "std::mutex_lock", "std::safe_thread", "std::atomic_guard"],
                    "answer": "std::lock_guard or std::unique_lock",
                    "topic": "Concurrency",
                    "explanation": "std::lock_guard acquires a mutex upon construction and automatically releases it upon destruction, even if an exception occurs."
                }
            ]
        }
    },

    "Data Structures & Algorithms": {
        "beginner": {
            "concepts": ["Asymptotic Analysis (Big-O, Big-Omega, Big-Theta)", "Arrays & Dynamic Arrays", "Singly & Doubly Linked Lists", "Stacks & Queues", "Linear & Binary Search"],
            "videos": [
                {"title": "Big O Notation and Time Complexity in 15 Minutes", "url": "https://www.youtube.com/watch?v=__vX2sjlpXU", "type": "video", "duration": "16m"},
                {"title": "Data Structures Easy to Advanced Course", "url": "https://www.youtube.com/watch?v=RBSGKlAvoiM", "type": "video", "duration": "8h 03m"}
            ],
            "notes": [
                {"title": "Big-O Cheat Sheet for Data Structures and Algorithms", "url": "https://www.bigocheatsheet.com/", "type": "pdf", "summary": "Time and space complexities for search, insert, and delete across all data structures."},
                {"title": "Linked Lists and Stacks Visualized", "url": "https://visualgo.net/en/list", "type": "notes", "summary": "Interactive animations of pointer manipulations and node insertions."}
            ],
            "project": "Undo/Redo History Manager and Browser Navigation Simulator using Stacks.",
            "quiz": [
                {
                    "question": "What is the worst-case time complexity of Binary Search on a sorted array of size n?",
                    "options": ["O(1)", "O(log n)", "O(n)", "O(n log n)"],
                    "answer": "O(log n)",
                    "topic": "Searching",
                    "explanation": "Binary search repeatedly divides the search interval in half, leading to logarithmic O(log n) time complexity."
                },
                {
                    "question": "Which principle does a Stack follow for adding and removing elements?",
                    "options": ["FIFO (First In First Out)", "LIFO (Last In First Out)", "LILO (Last In Last Out)", "Random Access"],
                    "answer": "LIFO (Last In First Out)",
                    "topic": "Stacks",
                    "explanation": "Stacks operate on a Last-In, First-Out (LIFO) order where the most recently added item is popped first."
                },
                {
                    "question": "What is the time complexity to insert a new node at the head of a Singly Linked List?",
                    "options": ["O(1)", "O(n)", "O(log n)", "O(n^2)"],
                    "answer": "O(1)",
                    "topic": "Linked Lists",
                    "explanation": "Inserting at the head requires simply pointing the new node to current head and updating head pointer in constant O(1) time."
                },
                {
                    "question": "Which data structure is primarily used to implement Breadth-First Search (BFS)?",
                    "options": ["Stack", "Queue", "Priority Queue", "Binary Search Tree"],
                    "answer": "Queue",
                    "topic": "Queues",
                    "explanation": "BFS explores nodes level by level using a FIFO Queue to track unvisited adjacent nodes."
                },
                {
                    "question": "What is the worst-case time complexity of accessing an element by index in a dynamic array?",
                    "options": ["O(1)", "O(log n)", "O(n)", "O(n log n)"],
                    "answer": "O(1)",
                    "topic": "Arrays",
                    "explanation": "Arrays provide direct constant-time O(1) random access using memory base address and offset."
                }
            ]
        },
        "intermediate": {
            "concepts": ["Sorting Algorithms (Merge Sort, Quick Sort, Heap Sort)", "Binary Trees & Binary Search Trees (BST)", "Hash Tables & Collision Resolution", "Heaps & Priority Queues", "Recursion & Divide and Conquer"],
            "videos": [
                {"title": "Merge Sort and Quick Sort Algorithms Explained", "url": "https://www.youtube.com/watch?v=alJswNJ4P3U", "type": "video", "duration": "30m"},
                {"title": "Binary Trees and Tree Traversals (Inorder, Preorder, Postorder)", "url": "https://www.youtube.com/watch?v=b_N4M-99Q1I", "type": "video", "duration": "45m"}
            ],
            "notes": [
                {"title": "Tree Data Structures and Balanced Trees", "url": "https://www.geeksforgeeks.org/binary-search-tree-data-structure/", "type": "notes", "summary": "Search, insertion, and deletion operations on BSTs and balanced trees."},
                {"title": "Hash Table Collisions: Chaining vs Open Addressing", "url": "https://en.wikipedia.org/wiki/Hash_table", "type": "notes", "summary": "Hashing theory, load factor, and collision resolution techniques."}
            ],
            "project": "Real-time Autocomplete Search Engine using Trie Data Structure and Priority Queue.",
            "quiz": [
                {
                    "question": "What is the worst-case time complexity of standard QuickSort when a poor pivot is selected?",
                    "options": ["O(n log n)", "O(n)", "O(n^2)", "O(log n)"],
                    "answer": "O(n^2)",
                    "topic": "Sorting",
                    "explanation": "When the smallest or largest element is consistently picked as pivot, the recursion degenerates to O(n^2)."
                },
                {
                    "question": "In a Max-Heap, which node always contains the maximum value in the entire tree?",
                    "options": ["The leftmost leaf node", "The root node", "The rightmost leaf node", "Any internal node"],
                    "answer": "The root node",
                    "topic": "Heaps",
                    "explanation": "By definition of a Max-Heap, the root node holds the maximum value and every parent is greater than its children."
                },
                {
                    "question": "Which traversal of a Binary Search Tree (BST) produces elements in sorted ascending order?",
                    "options": ["Preorder (Root, Left, Right)", "Inorder (Left, Root, Right)", "Postorder (Left, Right, Root)", "Level Order"],
                    "answer": "Inorder (Left, Root, Right)",
                    "topic": "Tree Traversals",
                    "explanation": "Inorder traversal visits Left subtree, current Node, then Right subtree, resulting in sorted output for a BST."
                },
                {
                    "question": "What technique handles hash collisions by chaining linked lists at each bucket?",
                    "options": ["Open Addressing", "Linear Probing", "Separate Chaining", "Double Hashing"],
                    "answer": "Separate Chaining",
                    "topic": "Hashing",
                    "explanation": "Separate chaining stores multiple collided keys in a linked list or secondary structure attached to each bucket index."
                },
                {
                    "question": "What is the average time complexity of Merge Sort?",
                    "options": ["O(n)", "O(n log n)", "O(n^2)", "O(log n)"],
                    "answer": "O(n log n)",
                    "topic": "Sorting",
                    "explanation": "Merge sort divides the array in half (log n steps) and merges subarrays linearly (n steps), consistently yielding O(n log n)."
                }
            ]
        },
        "advanced": {
            "concepts": ["Graph Algorithms (Dijkstra, Bellman-Ford, Kruskal, Prim, Topological Sort)", "Dynamic Programming (Memoization, Tabulation, Knapsack, LCS)", "Disjoint Set Union (DSU / Union-Find)", "Advanced Trees (Segment Trees, Fenwick Trees, AVL)", "String Algorithms (KMP, Rabin-Karp, Z-Algorithm)"],
            "videos": [
                {"title": "Dijkstra's Algorithm Shortest Path Visualization", "url": "https://www.youtube.com/watch?v=GazC3A4OQTE", "type": "video", "duration": "20m"},
                {"title": "Dynamic Programming - 5-Hour Course with Real Problems", "url": "https://www.youtube.com/watch?v=oBt53YbR9Kk", "type": "video", "duration": "5h 12m"}
            ],
            "notes": [
                {"title": "CP-Algorithms: Graph Theory & Shortest Paths", "url": "https://cp-algorithms.com/graph/dijkstra.html", "type": "notes", "summary": "Comprehensive implementations and proofs for shortest path and flow algorithms."},
                {"title": "Dynamic Programming Patterns Cheatsheet", "url": "https://leetcode.com/discuss/general-discussion/458695/dynamic-programming-patterns", "type": "pdf", "summary": "Knapsack, interval DP, state machines, and grid traversal problems."}
            ],
            "project": "GPS Shortest Navigation Route Planner using Dijkstra's Algorithm and Segment Trees.",
            "quiz": [
                {
                    "question": "Which algorithm is suitable for finding the shortest path in a weighted graph with negative edge weights (and detecting negative cycles)?",
                    "options": ["Dijkstra's Algorithm", "Bellman-Ford Algorithm", "Kruskal's Algorithm", "Floyd's Cycle Detection"],
                    "answer": "Bellman-Ford Algorithm",
                    "topic": "Graph Algorithms",
                    "explanation": "Bellman-Ford relaxes all edges |V|-1 times and can correctly handle and detect negative weight cycles, unlike Dijkstra."
                },
                {
                    "question": "What two core properties must a problem have to be solvable via Dynamic Programming?",
                    "options": ["Linear time and logarithmic space", "Optimal substructure and overlapping subproblems", "Greedy choice and greedy horizon", "Sorted inputs and unique keys"],
                    "answer": "Optimal substructure and overlapping subproblems",
                    "topic": "Dynamic Programming",
                    "explanation": "Dynamic programming applies when optimal solutions to subproblems combine into the overall optimal solution, and subproblems recur multiple times."
                },
                {
                    "question": "What is the time complexity of range query and single update in a Segment Tree?",
                    "options": ["O(1)", "O(log n)", "O(n)", "O(n log n)"],
                    "answer": "O(log n)",
                    "topic": "Advanced Data Structures",
                    "explanation": "Segment Trees allow both range queries (sum, min, max) and point updates in O(log n) time."
                },
                {
                    "question": "What is the time complexity of Kruskal's algorithm for Minimum Spanning Tree with |E| edges and |V| vertices?",
                    "options": ["O(|E| log |E|)", "O(|V|^2)", "O(|V| log |V|)", "O(|E| |V|)"],
                    "answer": "O(|E| log |E|)",
                    "topic": "Minimum Spanning Tree",
                    "explanation": "Kruskal sorts all edges in O(|E| log |E|) and uses Disjoint Set Union (DSU) with almost constant time near-linear operations."
                },
                {
                    "question": "What is the primary advantage of the Knuth-Morris-Pratt (KMP) string search algorithm over naive search?",
                    "options": ["Uses O(1) extra space", "Avoids re-examining characters in the text that have already matched, running in O(n + m) time", "Encrypts the pattern during search", "Works only on sorted strings"],
                    "answer": "Avoids re-examining characters in the text that have already matched, running in O(n + m) time",
                    "topic": "String Algorithms",
                    "explanation": "KMP precomputes a longest prefix suffix (LPS) array to skip redundant comparisons, achieving linear O(n + m) runtime."
                }
            ]
        }
    },

    "DBMS": {
        "beginner": {
            "concepts": ["Database Concepts & Relational Model", "SQL Fundamentals (SELECT, INSERT, UPDATE, DELETE)", "Primary Key, Foreign Key & Unique Constraints", "SQL Clauses (WHERE, ORDER BY, GROUP BY, HAVING)", "Aggregate Functions (COUNT, SUM, AVG, MIN, MAX)"],
            "videos": [
                {"title": "SQL Tutorial - Full Database Course for Beginners", "url": "https://www.youtube.com/watch?v=HXV3zeQKqGY", "type": "video", "duration": "4h 20m"},
                {"title": "Database Relational Keys Explained", "url": "https://www.youtube.com/watch?v=0w5_v_Zq9d0", "type": "video", "duration": "14m"}
            ],
            "notes": [
                {"title": "W3Schools SQL Reference Guide", "url": "https://www.w3schools.com/sql/", "type": "notes", "summary": "Interactive SQL tutorial covering basic CRUD, filtering, and aggregate queries."},
                {"title": "Relational Database Schema Design Primer", "url": "https://www.postgresqltutorial.com/", "type": "pdf", "summary": "Table creation, constraints, foreign keys, and integrity rules."}
            ],
            "project": "E-Commerce Database Schema and Reporting SQL Queries with SQLite.",
            "quiz": [
                {
                    "question": "Which SQL command is used to retrieve data from a database table?",
                    "options": ["GET", "EXTRACT", "SELECT", "PULL"],
                    "answer": "SELECT",
                    "topic": "SQL Basics",
                    "explanation": "The SELECT statement is standard SQL used to query and fetch records from tables."
                },
                {
                    "question": "What uniquely identifies each record in a relational database table?",
                    "options": ["Foreign Key", "Primary Key", "Index Pointer", "View Reference"],
                    "answer": "Primary Key",
                    "topic": "Database Keys",
                    "explanation": "A primary key constraint guarantees that each row has a unique, non-null identifier."
                },
                {
                    "question": "Which SQL clause is used to filter records resulting from a GROUP BY aggregation?",
                    "options": ["WHERE", "HAVING", "ORDER BY", "FILTER"],
                    "answer": "HAVING",
                    "topic": "SQL Clauses",
                    "explanation": "'HAVING' filters grouped records based on aggregate values, whereas 'WHERE' filters rows before grouping."
                },
                {
                    "question": "Which command removes all records from a table without logging individual row deletions?",
                    "options": ["DELETE FROM table;", "DROP TABLE table;", "TRUNCATE TABLE table;", "REMOVE ALL FROM table;"],
                    "answer": "TRUNCATE TABLE table;",
                    "topic": "SQL DDL vs DML",
                    "explanation": "TRUNCATE TABLE quickly removes all rows by deallocating table pages with minimal logging."
                },
                {
                    "question": "What constraint prevents a column from having NULL values in SQL?",
                    "options": ["UNIQUE", "NOT NULL", "CHECK", "DEFAULT"],
                    "answer": "NOT NULL",
                    "topic": "Constraints",
                    "explanation": "The NOT NULL constraint enforces that a column must always be assigned a valid non-null value."
                }
            ]
        },
        "intermediate": {
            "concepts": ["SQL Joins (INNER, LEFT, RIGHT, FULL OUTER)", "Subqueries & Common Table Expressions (CTEs)", "Database Normalization (1NF, 2NF, 3NF, BCNF)", "Indexes & B-Trees", "Views and Stored Procedures"],
            "videos": [
                {"title": "SQL Joins Explained Visually", "url": "https://www.youtube.com/watch?v=9yeOJ0ZMUYw", "type": "video", "duration": "18m"},
                {"title": "Database Normalization: 1NF, 2NF, 3NF, BCNF", "url": "https://www.youtube.com/watch?v=GFQaEYEc8_8", "type": "video", "duration": "40m"}
            ],
            "notes": [
                {"title": "Normalization in DBMS Guide", "url": "https://www.geeksforgeeks.org/database-normalization-introduction/", "type": "notes", "summary": "Removing insertion, update, and deletion anomalies via functional dependencies."},
                {"title": "Use The Index, Luke! - Guide to Database Performance", "url": "https://use-the-index-luke.com/", "type": "notes", "summary": "How B-Tree indexes work and how to write index-friendly SQL queries."}
            ],
            "project": "Hospital Patient and Appointment Management System with normalized schemas and multi-table JOIN reporting views.",
            "quiz": [
                {
                    "question": "Which type of SQL JOIN returns all rows from the left table and matched rows from the right table?",
                    "options": ["INNER JOIN", "LEFT JOIN", "RIGHT JOIN", "CROSS JOIN"],
                    "answer": "LEFT JOIN",
                    "topic": "SQL Joins",
                    "explanation": "LEFT JOIN (or LEFT OUTER JOIN) preserves all rows from the left table, filling right table columns with NULL if no match exists."
                },
                {
                    "question": "A table is in 3rd Normal Form (3NF) if it is in 2NF and has no:",
                    "options": ["Partial functional dependencies", "Transitive functional dependencies", "Primary keys", "Duplicate table names"],
                    "answer": "Transitive functional dependencies",
                    "topic": "Normalization",
                    "explanation": "3NF requires eliminating transitive dependencies, meaning non-prime attributes must depend solely on the candidate key."
                },
                {
                    "question": "What is the primary data structure used for database indexes in relational engines like MySQL InnoDB and PostgreSQL?",
                    "options": ["Binary Search Tree", "B+ Tree", "Linked List", "Min-Heap"],
                    "answer": "B+ Tree",
                    "topic": "Indexing",
                    "explanation": "B+ Trees keep data balanced on disk pages with high fan-out, providing efficient range scans and logarithmic lookups."
                },
                {
                    "question": "What does a Common Table Expression (CTE) begin with in SQL?",
                    "options": ["BEGIN CTE", "WITH", "CREATE TEMP TABLE", "DECLARE"],
                    "answer": "WITH",
                    "topic": "SQL CTEs",
                    "explanation": "A CTE is defined using the 'WITH' keyword followed by an alias and subquery."
                },
                {
                    "question": "What is the main drawback of creating too many indexes on a database table?",
                    "options": ["Slower SELECT query reads", "Slower INSERT, UPDATE, and DELETE operations", "Data loss during crashes", "Disables database backups"],
                    "answer": "Slower INSERT, UPDATE, and DELETE operations",
                    "topic": "Indexing Performance",
                    "explanation": "Every index must be updated whenever rows are inserted, updated, or deleted, adding disk write overhead."
                }
            ]
        },
        "advanced": {
            "concepts": ["ACID Properties & Transaction Management", "Concurrency Control (2PL, MVCC, Deadlocks)", "Query Optimization & Execution Plans (EXPLAIN ANALYZE)", "NoSQL Systems (Document, Key-Value, Graph, Columnar)", "Database Sharding & Replication"],
            "videos": [
                {"title": "ACID Properties in Databases Explained", "url": "https://www.youtube.com/watch?v=pomx4vvCGgg", "type": "video", "duration": "22m"},
                {"title": "Database Internals: How Query Optimization Works", "url": "https://www.youtube.com/watch?v=0h5o_rKqJ1M", "type": "video", "duration": "48m"}
            ],
            "notes": [
                {"title": "PostgreSQL Execution Plans and Tuning", "url": "https://www.postgresql.org/docs/current/using-explain.html", "type": "notes", "summary": "Analyzing sequential scans, index scans, cost estimation, and buffer hits."},
                {"title": "Designing Data-Intensive Applications: Transactions", "url": "https://dataintensive.net/", "type": "pdf", "summary": "Isolation levels, dirty reads, phantom reads, and serializability."}
            ],
            "project": "High-Throughput Financial Ledger with Two-Phase Locking, Deadlock Handling, and Read Replication.",
            "quiz": [
                {
                    "question": "What does the 'I' stand for in the ACID transaction model?",
                    "options": ["Integrity", "Isolation", "Immutability", "Indexing"],
                    "answer": "Isolation",
                    "topic": "ACID Properties",
                    "explanation": "Isolation ensures that concurrent transactions execute without interfering with one another's intermediate states."
                },
                {
                    "question": "What anomaly occurs when a transaction reads data that has been modified by another uncommitted transaction?",
                    "options": ["Dirty Read", "Non-repeatable Read", "Phantom Read", "Write Skew"],
                    "answer": "Dirty Read",
                    "topic": "Transaction Isolation",
                    "explanation": "A Dirty Read happens when Transaction A reads modifications made by Transaction B before B has committed (and B might roll back)."
                },
                {
                    "question": "How does Multi-Version Concurrency Control (MVCC) prevent readers from blocking writers?",
                    "options": ["By locking the entire database table", "By creating point-in-time snapshot versions of rows for readers", "By aborting all write transactions immediately", "By converting SQL queries to synchronous locks"],
                    "answer": "By creating point-in-time snapshot versions of rows for readers",
                    "topic": "Concurrency Control",
                    "explanation": "MVCC allows readers to view an older snapshot of data while writers write a new version, eliminating read-write locks."
                },
                {
                    "question": "What command allows you to inspect the query plan and estimated cost generated by the database optimizer?",
                    "options": ["CHECK PLAN", "EXPLAIN", "OPTIMIZE QUERY", "SHOW COST"],
                    "answer": "EXPLAIN",
                    "topic": "Query Optimization",
                    "explanation": "'EXPLAIN' (or 'EXPLAIN ANALYZE') reveals the execution strategy: sequential scans, index lookups, hash joins, and cost calculations."
                },
                {
                    "question": "What is database horizontal sharding?",
                    "options": ["Splitting table columns into multiple vertical tables", "Partitioning table rows across multiple independent physical database instances", "Compressing database backup files", "Replacing SQL with GraphQL"],
                    "answer": "Partitioning table rows across multiple independent physical database instances",
                    "topic": "Scalability",
                    "explanation": "Horizontal sharding partitions subsets of table rows based on a shard key across multiple servers to scale out write and storage capacity."
                }
            ]
        }
    },

    "Operating Systems": {
        "beginner": {
            "concepts": ["OS Architecture & Kernel vs User Mode", "Processes vs Threads", "Process States & Transitions", "Basic CPU Scheduling (FCFS, SJF, Round Robin)", "System Calls (fork, exec, wait)"],
            "videos": [
                {"title": "Operating Systems in 100 Seconds", "url": "https://www.youtube.com/watch?v=26QPDBe-NB8", "type": "video", "duration": "2m 30s"},
                {"title": "Introduction to Operating Systems Full Course", "url": "https://www.youtube.com/watch?v=vBURTt97EkA", "type": "video", "duration": "2h 45m"}
            ],
            "notes": [
                {"title": "Silberschatz OS Concepts: Processes & Threads", "url": "https://www.os-book.com/", "type": "notes", "summary": "Core concepts of process control blocks (PCB), context switching, and states."},
                {"title": "Linux System Calls Cheatsheet", "url": "https://man7.org/linux/man-pages/man2/syscalls.2.html", "type": "pdf", "summary": "POSIX system calls for process management, file I/O, and IPC."}
            ],
            "project": "Custom Interactive Command-Line Unix Shell in C with fork(), exec(), and process pipelining.",
            "quiz": [
                {
                    "question": "What is the primary difference between a process and a thread?",
                    "options": ["A thread has its own separate virtual address space; a process does not", "A process has its own address space, while threads of the same process share address space", "Threads cannot execute concurrently", "Processes are managed only by hardware"],
                    "answer": "A process has its own address space, while threads of the same process share address space",
                    "topic": "Processes & Threads",
                    "explanation": "Processes are isolated execution environments with distinct memory; threads within the same process share code, data, and open files."
                },
                {
                    "question": "Which system call creates a new child process in POSIX Unix systems?",
                    "options": ["spawn()", "fork()", "create()", "init()"],
                    "answer": "fork()",
                    "topic": "System Calls",
                    "explanation": "fork() duplicates the calling process, creating an exact child process with its own PID."
                },
                {
                    "question": "What data structure does the operating system kernel use to hold information about an active process?",
                    "options": ["PCB (Process Control Block)", "TCB (Task Control Buffer)", "Memory Map Table", "Inode Vector"],
                    "answer": "PCB (Process Control Block)",
                    "topic": "Process Management",
                    "explanation": "The PCB stores PID, program counter, CPU registers, scheduling priority, and memory management information."
                },
                {
                    "question": "Which CPU scheduling algorithm gives equal fixed time slices (quanta) to each ready process in cyclic order?",
                    "options": ["First-Come, First-Served (FCFS)", "Shortest Job First (SJF)", "Round Robin (RR)", "Priority Scheduling"],
                    "answer": "Round Robin (RR)",
                    "topic": "CPU Scheduling",
                    "explanation": "Round Robin assigns a fixed time quantum to each process in FIFO order, preempting it if it does not finish within the slice."
                },
                {
                    "question": "Why does a CPU switch between User Mode and Kernel Mode?",
                    "options": ["To boost CPU clock speed", "To protect critical hardware and memory resources from unauthorized user access", "To run multiple compilers at once", "To cool the CPU temperature"],
                    "answer": "To protect critical hardware and memory resources from unauthorized user access",
                    "topic": "Kernel Protection",
                    "explanation": "Dual-mode operation prevents buggy or malicious user programs from accessing privileged hardware or memory directly."
                }
            ]
        },
        "intermediate": {
            "concepts": ["Process Synchronization & Race Conditions", "Critical Section Problem & Semaphores/Mutexes", "Deadlocks (Coffman Conditions & Banker's Algorithm)", "Memory Management (Paging, Segmentation, MMU)", "Virtual Memory & Page Replacement (FIFO, LRU, Optimal)"],
            "videos": [
                {"title": "Deadlocks and the 4 Coffman Conditions Explained", "url": "https://www.youtube.com/watch?v=rWFH6kn_zfc", "type": "video", "duration": "24m"},
                {"title": "Paging and Virtual Memory in Operating Systems", "url": "https://www.youtube.com/watch?v=qcBIvnQt0Bw", "type": "video", "duration": "35m"}
            ],
            "notes": [
                {"title": "OS Memory Management & Virtual Memory", "url": "https://www.geeksforgeeks.org/virtual-memory-in-operating-system/", "type": "notes", "summary": "Page tables, TLB cache, page faults, and thrashing mechanics."},
                {"title": "Synchronization: Semaphores, Monitors, and Locks", "url": "https://pages.cs.wisc.edu/~remzi/OSTEP/", "type": "pdf", "summary": "Producer-Consumer problem, Dining Philosophers, and atomic instructions."}
            ],
            "project": "Simulation of Virtual Memory Page Replacement Algorithms (FIFO, LRU, Optimal) with hit/miss analytics.",
            "quiz": [
                {
                    "question": "Which of the following is NOT one of the four necessary Coffman conditions for a deadlock to occur?",
                    "options": ["Mutual Exclusion", "Hold and Wait", "No Preemption", "Paging Thrashing"],
                    "answer": "Paging Thrashing",
                    "topic": "Deadlocks",
                    "explanation": "The four Coffman conditions are Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait. Thrashing is related to memory paging."
                },
                {
                    "question": "What is the hardware component responsible for translating virtual addresses into physical addresses?",
                    "options": ["ALU", "MMU (Memory Management Unit)", "GPU", "DMA Controller"],
                    "answer": "MMU (Memory Management Unit)",
                    "topic": "Memory Management",
                    "explanation": "The Memory Management Unit (MMU) performs high-speed hardware address translation using page tables."
                },
                {
                    "question": "What occurs during a 'Page Fault' in an operating system?",
                    "options": ["A hardware disk head crashes", "A referenced page of memory is not currently loaded in physical RAM", "The operating system runs out of swap space", "A syntax error in assembly code"],
                    "answer": "A referenced page of memory is not currently loaded in physical RAM",
                    "topic": "Virtual Memory",
                    "explanation": "A page fault is an interrupt triggered when an instruction accesses a page that is mapped to virtual address space but not present in RAM."
                },
                {
                    "question": "What is the key advantage of a Semaphore over a simple spinlock in user applications?",
                    "options": ["Semaphores eliminate all context switches", "Semaphores put waiting threads to sleep rather than busy-waiting and burning CPU cycles", "Semaphores only work on single-core CPUs", "Semaphores cannot experience race conditions"],
                    "answer": "Semaphores put waiting threads to sleep rather than busy-waiting and burning CPU cycles",
                    "topic": "Synchronization",
                    "explanation": "A counting semaphore blocks waiting threads by putting them into a wait queue, avoiding CPU-wasting busy-wait loops."
                },
                {
                    "question": "What algorithm is used by operating systems to avoid deadlocks by testing for safe states?",
                    "options": ["Dijkstra's Banker's Algorithm", "Kruskal's Algorithm", "Aho-Corasick Algorithm", "Round Robin Algorithm"],
                    "answer": "Dijkstra's Banker's Algorithm",
                    "topic": "Deadlock Avoidance",
                    "explanation": "Banker's Algorithm simulates resource allocation for maximum possible claims before committing allocations to ensure a safe sequence exists."
                }
            ]
        },
        "advanced": {
            "concepts": ["File System Internals (Inodes, Ext4, NTFS, VFS)", "I/O Hardware & Disk Scheduling (SCAN, C-SCAN)", "Kernel Synchronization (RCU, Spinlocks, Futex)", "Containerization Internals (Namespaces, Cgroups, Chroot)", "Real-time Operating Systems (RTOS) & Hypervisors"],
            "videos": [
                {"title": "Linux Kernel Internals: Inodes and VFS Architecture", "url": "https://www.youtube.com/watch?v=0hX0_rXqP2Q", "type": "video", "duration": "42m"},
                {"title": "How Docker Actually Works: Linux Namespaces and Cgroups", "url": "https://www.youtube.com/watch?v=-YnMrh5vB8s", "type": "video", "duration": "30m"}
            ],
            "notes": [
                {"title": "Linux Kernel Development (Robert Love Notes)", "url": "https://kernelnewbies.org/", "type": "notes", "summary": "VFS layer, slab allocator, interrupt handlers, and bottom halves."},
                {"title": "Linux Namespaces and Cgroups Primer", "url": "https://man7.org/linux/man-pages/man7/namespaces.7.html", "type": "pdf", "summary": "PID, mount, network isolation, and CPU/memory resource throttling."}
            ],
            "project": "Minimal Linux Container Engine built in C/Python using namespaces, cgroups, and overlayfs.",
            "quiz": [
                {
                    "question": "What information is NOT stored inside a Unix/Linux Inode?",
                    "options": ["File permissions and owner ID", "File size and timestamps", "Disk block pointers", "File name"],
                    "answer": "File name",
                    "topic": "File Systems",
                    "explanation": "File names are stored in directory entries (dentries) which map names to inode numbers; the inode itself holds file metadata and data block pointers."
                },
                {
                    "question": "Which Linux kernel feature provides resource metering and throttling (CPU, memory, disk I/O) for containers?",
                    "options": ["Namespaces", "Control Groups (cgroups)", "SELinux", "AppArmor"],
                    "answer": "Control Groups (cgroups)",
                    "topic": "Containers",
                    "explanation": "cgroups limit, prioritize, and isolate hardware resource usage (CPU time, memory footprint, disk bandwidth) among process groups."
                },
                {
                    "question": "Which Linux namespace isolates network interfaces, routing tables, and port assignments?",
                    "options": ["mnt namespace", "net namespace", "pid namespace", "user namespace"],
                    "answer": "net namespace",
                    "topic": "Namespaces",
                    "explanation": "The network namespace (net) gives a process its own independent virtual network stack, IPs, and iptables rules."
                },
                {
                    "question": "What is the primary difference between Type-1 (Bare Metal) and Type-2 (Hosted) hypervisors?",
                    "options": ["Type-1 runs directly on hardware; Type-2 runs on top of a host operating system", "Type-2 is faster than Type-1", "Type-1 cannot run Windows guests", "Type-2 requires specialized motherboard firmware"],
                    "answer": "Type-1 runs directly on hardware; Type-2 runs on top of a host operating system",
                    "topic": "Virtualization",
                    "explanation": "Type-1 hypervisors (e.g., ESXi, Xen) run directly on physical hardware; Type-2 hypervisors (e.g., VirtualBox) run inside a host OS."
                },
                {
                    "question": "What does Read-Copy Update (RCU) achieve in high-performance kernel concurrency?",
                    "options": ["Locks reading threads during writes", "Allows zero-overhead wait-free reads while deferring memory reclamation until all readers finish", "Encrypts all kernel variables in memory", "Disables hardware interrupts completely"],
                    "answer": "Allows zero-overhead wait-free reads while deferring memory reclamation until all readers finish",
                    "topic": "Kernel Concurrency",
                    "explanation": "RCU provides lock-free read access to shared data structures by updating pointers atomically and freeing old copies only after a grace period."
                }
            ]
        }
    },

    "Computer Networks": {
        "beginner": {
            "concepts": ["OSI 7-Layer Model & TCP/IP Model", "Network Topologies (Star, Mesh, Bus)", "IP Addressing (IPv4 vs IPv6, Subnetting)", "Transport Protocols (TCP vs UDP)", "Common Application Protocols (HTTP, DNS, DHCP)"],
            "videos": [
                {"title": "Computer Networking Complete Course - Beginner to Advanced", "url": "https://www.youtube.com/watch?v=IPvYjXCsTg8", "type": "video", "duration": "5h 25m"},
                {"title": "TCP vs UDP in 4 Minutes", "url": "https://www.youtube.com/watch?v=uwoD5YsGACg", "type": "video", "duration": "4m 20s"}
            ],
            "notes": [
                {"title": "Cloudflare: What is the OSI Model?", "url": "https://www.cloudflare.com/learning/ddos/glossary/open-systems-interconnection-model-osi/", "type": "notes", "summary": "Physical, Data Link, Network, Transport, Session, Presentation, Application layers."},
                {"title": "IPv4 Subnetting & CIDR Cheatsheet", "url": "https://www.subnet-calculator.com/", "type": "pdf", "summary": "Subnet masks, broadcast addresses, and host calculation tables."}
            ],
            "project": "Network Ping and Port Scanner tool in Python with socket programming.",
            "quiz": [
                {
                    "question": "Which layer of the OSI model is responsible for logical IP addressing and routing packets across networks?",
                    "options": ["Data Link Layer (Layer 2)", "Network Layer (Layer 3)", "Transport Layer (Layer 4)", "Session Layer (Layer 5)"],
                    "answer": "Network Layer (Layer 3)",
                    "topic": "OSI Model",
                    "explanation": "Layer 3 (Network Layer) handles logical addressing (IP addresses) and routes packets across internetworks."
                },
                {
                    "question": "What is the key difference between TCP and UDP?",
                    "options": ["TCP is connection-oriented and reliable; UDP is connectionless and best-effort", "UDP provides guaranteed delivery; TCP does not", "TCP is faster than UDP for video streaming", "UDP uses 3-way handshakes"],
                    "answer": "TCP is connection-oriented and reliable; UDP is connectionless and best-effort",
                    "topic": "Transport Layer",
                    "explanation": "TCP establishes connections via three-way handshakes and guarantees packet ordering and reliability; UDP sends packets without handshakes."
                },
                {
                    "question": "What protocol translates human-readable domain names (e.g., google.com) into numeric IP addresses?",
                    "options": ["DHCP", "DNS", "ARP", "BGP"],
                    "answer": "DNS",
                    "topic": "Application Layer",
                    "explanation": "The Domain Name System (DNS) acts as the phonebook of the internet, resolving domain names into IP addresses."
                },
                {
                    "question": "How many total usable host IP addresses are available in a standard /24 IPv4 subnet?",
                    "options": ["256", "254", "128", "512"],
                    "answer": "254",
                    "topic": "Subnetting",
                    "explanation": "A /24 subnet has 2^(32-24) = 256 addresses, minus 2 (network address and broadcast address), leaving 254 usable hosts."
                },
                {
                    "question": "Which default port is assigned to secure HTTPS traffic?",
                    "options": ["80", "8080", "443", "22"],
                    "answer": "443",
                    "topic": "Protocols & Ports",
                    "explanation": "Port 443 is standard for encrypted HTTPS traffic, whereas unencrypted HTTP uses port 80."
                }
            ]
        },
        "intermediate": {
            "concepts": ["TCP Three-Way Handshake & Teardown", "TCP Congestion Control (Tahoe, Reno, CUBIC)", "Routing Protocols (OSPF, RIP, BGP)", "VLANs & Spanning Tree Protocol (STP)", "Network Address Translation (NAT) & Firewalls"],
            "videos": [
                {"title": "TCP Three-Way Handshake Explained with Wireshark", "url": "https://www.youtube.com/watch?v=bW_WkK7A3d0", "type": "video", "duration": "15m"},
                {"title": "BGP Routing Protocol Fundamentals", "url": "https://www.youtube.com/watch?v=0hK2_wXzR1A", "type": "video", "duration": "35m"}
            ],
            "notes": [
                {"title": "Wireshark Packet Analysis Guide", "url": "https://www.wireshark.org/docs/wsug_html_chunked/", "type": "notes", "summary": "Capturing packets, analyzing TCP flags, SYN, ACK, FIN, and RST segments."},
                {"title": "Routing Protocols: Distance Vector vs Link State", "url": "https://www.ciscopress.com/", "type": "pdf", "summary": "Dijkstra algorithm in OSPF, Bellman-Ford in RIP, and autonomous system policies in BGP."}
            ],
            "project": "Multi-threaded Chat Server with custom TCP protocol, room routing, and packet packet sniffing analysis.",
            "quiz": [
                {
                    "question": "What is the correct sequence of TCP flags exchanged during the standard three-way connection handshake?",
                    "options": ["SYN -> SYN-ACK -> ACK", "ACK -> SYN -> SYN-ACK", "SYN -> ACK -> DATA", "HELLO -> ACK -> ESTABLISHED"],
                    "answer": "SYN -> SYN-ACK -> ACK",
                    "topic": "TCP Handshake",
                    "explanation": "Client sends SYN, server responds with SYN-ACK, and client acknowledges with ACK to establish a TCP session."
                },
                {
                    "question": "What does the Spanning Tree Protocol (STP) prevent in Ethernet Local Area Networks?",
                    "options": ["IP address conflicts", "Broadcast storms caused by switching loops", "Unauthorized wireless connections", "Packet sniffing"],
                    "answer": "Broadcast storms caused by switching loops",
                    "topic": "Switching",
                    "explanation": "STP disables redundant links logically to prevent bridge/switch loops and catastrophic broadcast storms."
                },
                {
                    "question": "Which protocol resolves a known IPv4 address into its corresponding physical Layer 2 MAC address?",
                    "options": ["DNS", "DHCP", "ARP (Address Resolution Protocol)", "ICMP"],
                    "answer": "ARP (Address Resolution Protocol)",
                    "topic": "Network Layer",
                    "explanation": "ARP broadcasts on the local LAN segment to discover the hardware MAC address associated with a specific IP."
                },
                {
                    "question": "What does NAT (Network Address Translation) allow a local private network to do?",
                    "options": ["Encrypt all packet payloads automatically", "Share a single public IPv4 address across multiple private devices", "Increase physical cable bandwidth", "Assign domain names to servers"],
                    "answer": "Share a single public IPv4 address across multiple private devices",
                    "topic": "NAT",
                    "explanation": "NAT maps multiple private IP addresses (e.g. 192.168.x.x) to a public IP address using port multiplexing (PAT)."
                },
                {
                    "question": "Which routing protocol is an exterior gateway protocol used to route traffic between Autonomous Systems (AS) across the global Internet?",
                    "options": ["RIP", "OSPF", "BGP (Border Gateway Protocol)", "EIGRP"],
                    "answer": "BGP (Border Gateway Protocol)",
                    "topic": "Routing",
                    "explanation": "BGP is the path-vector protocol that routes data between internet service providers and autonomous systems globally."
                }
            ]
        },
        "advanced": {
            "concepts": ["Software-Defined Networking (SDN & OpenFlow)", "TLS/SSL Cryptographic Handshake (v1.3)", "HTTP/2 and HTTP/3 (QUIC Protocol over UDP)", "Network Performance & TCP BBR Algorithm", "Quality of Service (QoS) & Traffic Shaping"],
            "videos": [
                {"title": "QUIC and HTTP/3: The Future of the Internet", "url": "https://www.youtube.com/watch?v=al8_V9-Hk-0", "type": "video", "duration": "28m"},
                {"title": "How TLS 1.3 Handshake Secures Web Connections", "url": "https://www.youtube.com/watch?v=1uDEte_N14g", "type": "video", "duration": "20m"}
            ],
            "notes": [
                {"title": "RFC 9000: QUIC - A UDP-Based Multiplexed and Secure Transport", "url": "https://datatracker.ietf.org/doc/html/rfc9000", "type": "notes", "summary": "Eliminating head-of-line blocking and reducing connection latency with 0-RTT handshakes."},
                {"title": "Software Defined Networking Architecture (ONF)", "url": "https://opennetworking.org/", "type": "pdf", "summary": "Decoupling network control plane from data forwarding plane."}
            ],
            "project": "High-Performance Reverse Proxy and Load Balancer with HTTP/2 and Round-Robin Health Checking.",
            "quiz": [
                {
                    "question": "What underlying transport protocol does HTTP/3 use instead of standard TCP?",
                    "options": ["SCTP", "QUIC (built on UDP)", "IPsec", "Raw Ethernet frames"],
                    "answer": "QUIC (built on UDP)",
                    "topic": "HTTP/3",
                    "explanation": "HTTP/3 replaces TCP with QUIC over UDP, providing multiplexing without head-of-line blocking and faster 0-RTT handshakes."
                },
                {
                    "question": "What is the primary architectural concept behind Software-Defined Networking (SDN)?",
                    "options": ["Replacing fiber optics with copper", "Decoupling the control plane from the data forwarding plane", "Running all routers inside web browsers", "Disabling packet inspection"],
                    "answer": "Decoupling the control plane from the data forwarding plane",
                    "topic": "SDN",
                    "explanation": "SDN separates the decision-making logic (control plane) into a centralized controller away from the underlying switches (data plane)."
                },
                {
                    "question": "What does a 0-RTT handshake in TLS 1.3 allow clients to achieve?",
                    "options": ["Send encrypted application data in the very first round trip to a previously visited server", "Bypass all certificate validation", "Eliminate asymmetric key exchanges permanently", "Achieve infinite bandwidth"],
                    "answer": "Send encrypted application data in the very first round trip to a previously visited server",
                    "topic": "TLS 1.3",
                    "explanation": "In TLS 1.3, clients that have communicated with a server previously can send early encrypted data in the ClientHello without waiting for the server response."
                },
                {
                    "question": "What is head-of-line (HOL) blocking in standard TCP multi-stream environments?",
                    "options": ["A router cable failure", "A single lost packet halts delivery of all subsequent data streams until the lost packet is retransmitted", "A DNS server timeout", "A firewall rejecting SYN packets"],
                    "answer": "A single lost packet halts delivery of all subsequent data streams until the lost packet is retransmitted",
                    "topic": "TCP Limitations",
                    "explanation": "Because TCP guarantees strictly ordered byte streams, a single dropped segment delays all multiplexed streams until retransmitted."
                },
                {
                    "question": "Which TCP congestion control algorithm created by Google regulates pacing based on model-estimated bottleneck bandwidth and round-trip time?",
                    "options": ["TCP Reno", "TCP Tahoe", "TCP BBR (Bottleneck Bandwidth and RTT)", "TCP Cubic"],
                    "answer": "TCP BBR (Bottleneck Bandwidth and RTT)",
                    "topic": "Congestion Control",
                    "explanation": "BBR measures real maximum bandwidth and minimum latency instead of treating packet loss as a crude indicator of congestion."
                }
            ]
        }
    },

    "Web Development": {
        "beginner": {
            "concepts": ["Semantic HTML5 Elements", "CSS Fundamentals (Selectors, Box Model, Colors)", "CSS Flexbox Layouts", "JavaScript Basics (Variables, DOM Manipulation, Events)", "Responsive Design with Media Queries"],
            "videos": [
                {"title": "HTML and CSS Crash Course for Beginners", "url": "https://www.youtube.com/watch?v=mU6anWqZJcc", "type": "video", "duration": "2h 02m"},
                {"title": "JavaScript DOM Manipulation in 20 Minutes", "url": "https://www.youtube.com/watch?v=5fb2aPlgoys", "type": "video", "duration": "21m"}
            ],
            "notes": [
                {"title": "MDN Web Docs: Learn HTML", "url": "https://developer.mozilla.org/en-US/docs/Learn/HTML", "type": "notes", "summary": "Semantic markup, forms, accessibility, and modern structural tags."},
                {"title": "CSS Tricks: Complete Guide to Flexbox", "url": "https://css-tricks.com/snippets/css/a-guide-to-flexbox/", "type": "pdf", "summary": "Visual diagram guide to flex-direction, justify-content, and align-items."}
            ],
            "project": "Responsive Portfolio Website with dark mode toggle, contact form validation, and interactive modals.",
            "quiz": [
                {
                    "question": "Which HTML5 element represents self-contained content that could be distributed independently (e.g., a blog post)?",
                    "options": ["<section>", "<article>", "<aside>", "<div>"],
                    "answer": "<article>",
                    "topic": "Semantic HTML",
                    "explanation": "The <article> element specifies independent, self-contained content like blog posts, news stories, or forum comments."
                },
                {
                    "question": "In the standard CSS box model, what is the space between the content edge and the border?",
                    "options": ["Margin", "Padding", "Outline", "Gutter"],
                    "answer": "Padding",
                    "topic": "CSS Box Model",
                    "explanation": "Padding is the internal spacing between content and the border; margin is the external space outside the border."
                },
                {
                    "question": "Which CSS property is used in Flexbox to align items along the primary main axis?",
                    "options": ["align-items", "justify-content", "align-content", "flex-wrap"],
                    "answer": "justify-content",
                    "topic": "CSS Flexbox",
                    "explanation": "'justify-content' aligns flex items along the main axis (horizontal by default)."
                },
                {
                    "question": "How do you select an HTML element with the id 'header' in JavaScript using the DOM API?",
                    "options": ["document.select('#header')", "document.getElementById('header')", "document.getElement('.header')", "window.findElement('header')"],
                    "answer": "document.getElementById('header')",
                    "topic": "JavaScript DOM",
                    "explanation": "document.getElementById('header') returns the unique DOM element with that matching id attribute."
                },
                {
                    "question": "Which JavaScript method is used to attach a click event handler to a button element?",
                    "options": ["button.onClick(fn)", "button.addEventListener('click', fn)", "button.listen('click', fn)", "button.attachEvent('click', fn)"],
                    "answer": "button.addEventListener('click', fn)",
                    "topic": "Event Handling",
                    "explanation": "addEventListener() is standard across browsers for registering event listeners on DOM elements."
                }
            ]
        },
        "intermediate": {
            "concepts": ["Asynchronous JavaScript (Promises, async/await, Fetch API)", "CSS Grid Systems & Advanced Animation", "Component Architecture & State Management", "Node.js & Express REST APIs", "Web Security Fundamentals (CORS, XSS, CSRF)"],
            "videos": [
                {"title": "Async Await and JavaScript Promises Explained", "url": "https://www.youtube.com/watch?v=spvYqO_K_10", "type": "video", "duration": "25m"},
                {"title": "Node.js and Express REST API Tutorial", "url": "https://www.youtube.com/watch?v=-MTSQjw5DrM", "type": "video", "duration": "1h 12m"}
            ],
            "notes": [
                {"title": "MDN: Working with Fetch API", "url": "https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch", "type": "notes", "summary": "Making HTTP requests, parsing JSON responses, and handling network errors."},
                {"title": "OWASP Top Ten Web Application Security Risks", "url": "https://owasp.org/www-project-top-ten/", "type": "pdf", "summary": "Preventing injection, broken authentication, and cross-site scripting."}
            ],
            "project": "Full-Stack Task Board (Kanban) with Node.js/Express backend, REST API, and local storage state persistence.",
            "quiz": [
                {
                    "question": "What is the return type of the browser's built-in fetch() function?",
                    "options": ["A JSON object", "A Promise that resolves to a Response object", "A XMLHttpRequest instance", "A raw text string"],
                    "answer": "A Promise that resolves to a Response object",
                    "topic": "Fetch API",
                    "explanation": "fetch() initiates an asynchronous request and immediately returns a Promise that resolves to the Response object."
                },
                {
                    "question": "What security vulnerability occurs when an attacker injects malicious client-side script into web pages viewed by other users?",
                    "options": ["SQL Injection", "Cross-Site Scripting (XSS)", "Denial of Service (DoS)", "DNS Spoofing"],
                    "answer": "Cross-Site Scripting (XSS)",
                    "topic": "Web Security",
                    "explanation": "XSS attacks occur when untrusted user input is rendered directly into the DOM without sanitization, executing malicious JavaScript."
                },
                {
                    "question": "What does CORS stand for in browser web architecture?",
                    "options": ["Cross-Origin Resource Sharing", "Centralized Object Routing Standard", "Client-Oriented Rendering System", "Cascading Overlay Resource Sheet"],
                    "answer": "Cross-Origin Resource Sharing",
                    "topic": "Browser Security",
                    "explanation": "CORS is an HTTP-header based mechanism that allows servers to specify any origins other than its own from which a browser should permit loading resources."
                },
                {
                    "question": "In Express.js, what function signature identifies a middleware callback?",
                    "options": ["(request, response)", "(req, res, next)", "(error, result)", "(event, context)"],
                    "answer": "(req, res, next)",
                    "topic": "Node/Express",
                    "explanation": "Express middleware functions accept three parameters: req (request), res (response), and next (function to pass control to the next handler)."
                },
                {
                    "question": "Which CSS Grid property specifies columns with fractional flexible sizing?",
                    "options": ["grid-template-columns: repeat(3, 1fr);", "grid-columns: 3 flex;", "columns: 1fr 1fr 1fr;", "grid-size: auto 3;"],
                    "answer": "grid-template-columns: repeat(3, 1fr);",
                    "topic": "CSS Grid",
                    "explanation": "'grid-template-columns: repeat(3, 1fr);' sets up 3 equal columns each occupying one fractional unit (1fr) of available space."
                }
            ]
        },
        "advanced": {
            "concepts": ["Server-Side Rendering (SSR) & Static Site Generation (SSG)", "WebSockets & Real-Time Full-Duplex Communication", "Web Performance Optimization (Core Web Vitals, Code Splitting)", "Progressive Web Apps (Service Workers, Offline Storage)", "Micro-frontends & Edge Computing"],
            "videos": [
                {"title": "WebSockets in 100 Seconds & Full Tutorial", "url": "https://www.youtube.com/watch?v=1BfCnjr_VlA", "type": "video", "duration": "14m"},
                {"title": "Core Web Vitals and Web Performance Masterclass", "url": "https://www.youtube.com/watch?v=AQqIZgkNz2A", "type": "video", "duration": "45m"}
            ],
            "notes": [
                {"title": "Google Web Vitals: LCP, INP, CLS Guidelines", "url": "https://web.dev/vitals/", "type": "notes", "summary": "Optimizing Largest Contentful Paint, Interaction to Next Paint, and Cumulative Layout Shift."},
                {"title": "Service Workers and PWA Architecture", "url": "https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API", "type": "pdf", "summary": "Background synchronization, caching strategies, and offline-first design."}
            ],
            "project": "Real-Time Collaborative Code Editor and Whiteboard using WebSockets, Web Workers, and PWA offline support.",
            "quiz": [
                {
                    "question": "How does WebSocket communication fundamentally differ from standard HTTP polling?",
                    "options": ["WebSockets only support text, not binary", "WebSockets provide a persistent, bi-directional, full-duplex TCP connection over a single socket", "WebSockets encrypt data by default without TLS", "WebSockets use UDP packets"],
                    "answer": "WebSockets provide a persistent, bi-directional, full-duplex TCP connection over a single socket",
                    "topic": "WebSockets",
                    "explanation": "After an initial HTTP handshake, WebSockets keep an open TCP connection allowing either server or client to push messages instantly."
                },
                {
                    "question": "What is the Core Web Vital metric that measures web page visual stability and unexpected layout shifts?",
                    "options": ["LCP (Largest Contentful Paint)", "INP (Interaction to Next Paint)", "CLS (Cumulative Layout Shift)", "TTFB (Time to First Byte)"],
                    "answer": "CLS (Cumulative Layout Shift)",
                    "topic": "Performance",
                    "explanation": "CLS quantifies how much elements unexpectedly move around on the screen during page load."
                },
                {
                    "question": "What runs in the background of the browser to intercept network requests and enable offline PWA experiences?",
                    "options": ["Web Worker", "Service Worker", "Shared Worker", "DOM Shadow Root"],
                    "answer": "Service Worker",
                    "topic": "PWA",
                    "explanation": "Service Workers act as client-side proxy servers that intercept network requests, manage cache storage, and support push notifications."
                },
                {
                    "question": "What is the primary SEO and initial load benefit of Server-Side Rendering (SSR) compared to Client-Side Rendering (CSR)?",
                    "options": ["SSR eliminates server CPU usage", "SSR sends fully rendered HTML to the browser, improving indexability and first contentful paint", "SSR deletes all JavaScript bundle requirements", "SSR works without an internet connection"],
                    "answer": "SSR sends fully rendered HTML to the browser, improving indexability and first contentful paint",
                    "topic": "Rendering Strategies",
                    "explanation": "SSR generates complete HTML on the server on each request so web crawlers and users see immediate content before JavaScript hydrations."
                },
                {
                    "question": "What technique loads JavaScript chunks only when a user navigates to a specific route or clicks a component?",
                    "options": ["Tree Shaking", "Code Splitting / Dynamic Imports", "Minification", "Gzip Compression"],
                    "answer": "Code Splitting / Dynamic Imports",
                    "topic": "Bundling & Optimization",
                    "explanation": "Code splitting uses dynamic import() to split the application into separate bundles downloaded only on demand."
                }
            ]
        }
    },

    "Machine Learning": {
        "beginner": {
            "concepts": ["Supervised vs Unsupervised vs Reinforcement Learning", "Linear Regression & Mean Squared Error (MSE)", "Logistic Regression & Classification Metrics", "Train/Test Splits & Cross-Validation", "Overfitting, Underfitting & Bias-Variance Tradeoff"],
            "videos": [
                {"title": "Machine Learning for Beginners - Full Course", "url": "https://www.youtube.com/watch?v=NWON8864oSE", "type": "video", "duration": "3h 40m"},
                {"title": "Bias and Variance Tradeoff Explained Visually", "url": "https://www.youtube.com/watch?v=EuBBz3bI-aA", "type": "video", "duration": "14m"}
            ],
            "notes": [
                {"title": "Scikit-Learn User Guide: Supervised Learning", "url": "https://scikit-learn.org/stable/supervised_learning.html", "type": "notes", "summary": "Linear models, logistic regression, decision trees, and model evaluation metrics."},
                {"title": "Machine Learning Cheatsheet: Regression & Classification", "url": "https://ml-cheatsheet.readthedocs.io/en/latest/", "type": "pdf", "summary": "Cost functions, gradient descent formulas, and evaluation formulas."}
            ],
            "project": "House Price Prediction Model using Linear Regression, Feature Scaling, and Scikit-Learn.",
            "quiz": [
                {
                    "question": "In supervised learning, what do training datasets contain that unsupervised datasets lack?",
                    "options": ["Hyperparameters", "Ground truth target labels", "Feature matrices", "Normalized numerical values"],
                    "answer": "Ground truth target labels",
                    "topic": "ML Fundamentals",
                    "explanation": "Supervised learning trains models on input features paired with correct ground-truth labels."
                },
                {
                    "question": "What does a high training accuracy combined with very low test accuracy typically indicate?",
                    "options": ["Underfitting", "Overfitting (high variance)", "High bias", "Optimal convergence"],
                    "answer": "Overfitting (high variance)",
                    "topic": "Model Evaluation",
                    "explanation": "Overfitting occurs when a model memorizes noise in the training set and fails to generalize to unseen test data."
                },
                {
                    "question": "Which metric is most appropriate for evaluating an imbalanced classification dataset (e.g., fraud detection with 99.9% negative cases)?",
                    "options": ["Accuracy", "F1-Score / Precision-Recall AUC", "Mean Absolute Error", "R-squared"],
                    "answer": "F1-Score / Precision-Recall AUC",
                    "topic": "Metrics",
                    "explanation": "Accuracy is misleading on skewed data (predicting all negative gives 99.9% accuracy); F1-score balances precision and recall."
                },
                {
                    "question": "What is the primary optimization algorithm used to minimize cost functions by taking steps in the direction of steepest descent?",
                    "options": ["K-Means", "Gradient Descent", "Random Forest", "Principal Component Analysis"],
                    "answer": "Gradient Descent",
                    "topic": "Optimization",
                    "explanation": "Gradient descent iteratively adjusts parameters in the opposite direction of the loss function gradient to reach a minimum."
                },
                {
                    "question": "What is the purpose of k-fold cross-validation?",
                    "options": ["To increase training dataset size artificially", "To obtain a more reliable, robust estimate of model performance across data splits", "To eliminate the need for hyperparameter tuning", "To speed up GPU compute"],
                    "answer": "To obtain a more reliable, robust estimate of model performance across data splits",
                    "topic": "Validation",
                    "explanation": "K-fold divides data into k partitions and rotates validation sets, reducing variance associated with a single split."
                }
            ]
        },
        "intermediate": {
            "concepts": ["Decision Trees & Random Forests (Bagging)", "Gradient Boosting (XGBoost, LightGBM)", "Clustering Algorithms (K-Means, DBSCAN)", "Dimensionality Reduction (PCA, t-SNE)", "Feature Engineering & Data Preprocessing Pipelines"],
            "videos": [
                {"title": "StatQuest: Random Forests and Decision Trees", "url": "https://www.youtube.com/watch?v=J4Wdy0Wc_xQ", "type": "video", "duration": "20m"},
                {"title": "Principal Component Analysis (PCA) Clearly Explained", "url": "https://www.youtube.com/watch?v=FgakZw6K1QQ", "type": "video", "duration": "21m"}
            ],
            "notes": [
                {"title": "XGBoost Documentation and Best Practices", "url": "https://xgboost.readthedocs.io/en/stable/", "type": "notes", "summary": "Boosting principles, tree pruning, regularized objective functions, and parameters."},
                {"title": "Feature Engineering for Machine Learning", "url": "https://towardsdatascience.com/", "type": "pdf", "summary": "One-hot encoding, imputation, outlier handling, and StandardScaler."}
            ],
            "project": "Customer Churn Prediction and Segmentation using XGBoost and K-Means Clustering.",
            "quiz": [
                {
                    "question": "What ensemble technique does Random Forest use to combine multiple decision trees?",
                    "options": ["Boosting", "Bagging (Bootstrap Aggregating)", "Stacking", "Cascading"],
                    "answer": "Bagging (Bootstrap Aggregating)",
                    "topic": "Ensemble Methods",
                    "explanation": "Random Forest builds multiple independent decision trees on bootstrapped data samples and averages their predictions."
                },
                {
                    "question": "What is the core difference between Bagging and Boosting?",
                    "options": ["Bagging trains models sequentially; Boosting trains them in parallel", "Boosting trains models sequentially to correct errors of previous models; Bagging trains independent models in parallel", "Bagging is only for regression; Boosting is only for classification", "Boosting does not use decision trees"],
                    "answer": "Boosting trains models sequentially to correct errors of previous models; Bagging trains independent models in parallel",
                    "topic": "Ensemble Learning",
                    "explanation": "Boosting fits each subsequent weak learner to the residual errors of the existing ensemble, whereas bagging trains parallel independent trees."
                },
                {
                    "question": "What is the primary objective of Principal Component Analysis (PCA)?",
                    "options": ["To increase the number of features in a dataset", "To reduce dimensionality while preserving maximum data variance", "To label unlabelled data points automatically", "To optimize neural network weights"],
                    "answer": "To reduce dimensionality while preserving maximum data variance",
                    "topic": "Dimensionality Reduction",
                    "explanation": "PCA projects high-dimensional data onto orthogonal axes (principal components) that maximize variance."
                },
                {
                    "question": "Which clustering algorithm identifies clusters of arbitrary shapes and separates outliers as noise points?",
                    "options": ["K-Means", "DBSCAN (Density-Based Spatial Clustering)", "Linear Discriminant Analysis", "Gaussian Mixture Models"],
                    "answer": "DBSCAN (Density-Based Spatial Clustering)",
                    "topic": "Unsupervised Learning",
                    "explanation": "DBSCAN groups points based on density within a radius (epsilon) and min samples, effectively discovering non-linear shapes and marking noise."
                },
                {
                    "question": "What metric is commonly used to find the optimal number of clusters (k) in K-Means clustering?",
                    "options": ["ROC-AUC curve", "Elbow method (Inertia/WCSS) and Silhouette Score", "Mean Squared Error", "Confusion Matrix"],
                    "answer": "Elbow method (Inertia/WCSS) and Silhouette Score",
                    "topic": "Clustering",
                    "explanation": "The elbow plot (within-cluster sum of squares) and silhouette score assess cluster cohesion and separation to pick k."
                }
            ]
        },
        "advanced": {
            "concepts": ["Deep Learning Foundations & Backpropagation", "Convolutional Neural Networks (CNNs) & Computer Vision", "Recurrent Networks & Attention Mechanism", "Model Deployment & Serving (ONNX, TorchScript, Docker)", "MLOps (Data Versioning, MLflow, Model Monitoring)"],
            "videos": [
                {"title": "Neural Networks and Backpropagation Calculus", "url": "https://www.youtube.com/watch?v=Ilg3gGewQ5U", "type": "video", "duration": "19m"},
                {"title": "Introduction to MLOps: Machine Learning Operations", "url": "https://www.youtube.com/watch?v=06-AZXmwHjo", "type": "video", "duration": "40m"}
            ],
            "notes": [
                {"title": "PyTorch Official Deep Learning Tutorials", "url": "https://pytorch.org/tutorials/", "type": "notes", "summary": "Tensors, autograd, custom nn.Module architectures, and training loops."},
                {"title": "MLflow End-to-End Tracking Guide", "url": "https://mlflow.org/docs/latest/index.html", "type": "pdf", "summary": "Experiment tracking, model registry, artifact storage, and reproducible pipelines."}
            ],
            "project": "End-to-End Image Classification API with PyTorch, Docker, MLflow, and drift monitoring.",
            "quiz": [
                {
                    "question": "What mathematical rule is the foundation of the backpropagation algorithm in neural networks?",
                    "options": ["Bayes' Theorem", "The Chain Rule of Calculus", "Pythagorean Theorem", "L'Hopital's Rule"],
                    "answer": "The Chain Rule of Calculus",
                    "topic": "Backpropagation",
                    "explanation": "Backpropagation computes partial derivatives of the loss function with respect to weights by repeatedly applying the chain rule from output layer to input layer."
                },
                {
                    "question": "Which activation function helps alleviate the vanishing gradient problem in deep neural networks compared to Sigmoid?",
                    "options": ["Step function", "ReLU (Rectified Linear Unit)", "Tanh", "Linear function"],
                    "answer": "ReLU (Rectified Linear Unit)",
                    "topic": "Activation Functions",
                    "explanation": "ReLU has a constant derivative of 1 for positive inputs, preventing gradients from decaying exponentially in deep architectures."
                },
                {
                    "question": "What layer in a Convolutional Neural Network (CNN) reduces spatial dimensions (width and height) to downsample feature maps?",
                    "options": ["Dense layer", "Pooling layer (e.g., MaxPooling)", "BatchNormalization layer", "Dropout layer"],
                    "answer": "Pooling layer (e.g., MaxPooling)",
                    "topic": "CNNs",
                    "explanation": "Pooling layers downsample feature map dimensions, reducing computation and introducing spatial invariance."
                },
                {
                    "question": "What open format allows machine learning models trained in PyTorch or TensorFlow to be exported for high-performance cross-platform inference?",
                    "options": ["JSON", "ONNX (Open Neural Network Exchange)", "CSV", "XML"],
                    "answer": "ONNX (Open Neural Network Exchange)",
                    "topic": "Model Deployment",
                    "explanation": "ONNX provides an open graph format for representing deep learning models, enabling deployment across hardware runtimes like TensorRT and OpenVINO."
                },
                {
                    "question": "What phenomenon occurs when the statistical properties of production input data change over time, degrading model accuracy?",
                    "options": ["Data / Concept Drift", "Kernel Panics", "Overfitting", "Backpropagation error"],
                    "answer": "Data / Concept Drift",
                    "topic": "MLOps",
                    "explanation": "Data drift (covariate shift) and concept drift occur when real-world distributions shift away from training distributions, necessitating retraining."
                }
            ]
        }
    },

    "Artificial Intelligence": {
        "beginner": {
            "concepts": ["History & Scope of AI (Symbolic vs Statistical AI)", "Search Algorithms (Uninformed: BFS, DFS)", "Informed Search (A* Search & Heuristics)", "Game Playing & Minimax Algorithm", "Knowledge Representation & Propositional Logic"],
            "videos": [
                {"title": "Artificial Intelligence in 5 Minutes", "url": "https://www.youtube.com/watch?v=2ePf9rue1Ao", "type": "video", "duration": "5m 15s"},
                {"title": "A* Search Algorithm Explained Visually", "url": "https://www.youtube.com/watch?v=ySN5Wnu88nE", "type": "video", "duration": "12m"}
            ],
            "notes": [
                {"title": "Russell & Norvig: AI - A Modern Approach Notes", "url": "https://aima.cs.berkeley.edu/", "type": "notes", "summary": "Intelligent agents, state space representation, search algorithms, and games."},
                {"title": "Minimax Algorithm with Alpha-Beta Pruning", "url": "https://www.geeksforgeeks.org/minimax-algorithm-in-game-theory-set-1-introduction/", "type": "pdf", "summary": "Two-player adversarial search trees and evaluation heuristics."}
            ],
            "project": "AI Pathfinding Maze Solver using A* Search with Manhattan and Euclidean heuristics.",
            "quiz": [
                {
                    "question": "What evaluation function does the A* search algorithm use to select which node to expand next?",
                    "options": ["f(n) = g(n) + h(n)", "f(n) = g(n) - h(n)", "f(n) = g(n) * h(n)", "f(n) = h(n) / g(n)"],
                    "answer": "f(n) = g(n) + h(n)",
                    "topic": "A* Search",
                    "explanation": "A* calculates f(n) = g(n) + h(n), where g(n) is the exact cost from start to node n, and h(n) is the estimated heuristic cost from n to goal."
                },
                {
                    "question": "For A* search to guarantee finding an optimal path, what property must the heuristic function h(n) satisfy?",
                    "options": ["It must be non-linear", "It must be admissible (never overestimate the true cost to reach the goal)", "It must always return 0", "It must be calculated using neural networks"],
                    "answer": "It must be admissible (never overestimate the true cost to reach the goal)",
                    "topic": "Heuristic Search",
                    "explanation": "An admissible heuristic never overestimates the actual cost to reach the goal, ensuring A* never overlooks an optimal path."
                },
                {
                    "question": "Which algorithm is standard for determining optimal moves in two-player zero-sum games like Chess or Tic-Tac-Toe?",
                    "options": ["K-Nearest Neighbors", "Minimax Algorithm", "Dijkstra's Algorithm", "Apriori Algorithm"],
                    "answer": "Minimax Algorithm",
                    "topic": "Adversarial Search",
                    "explanation": "Minimax assumes the opponent plays optimally, alternating between maximizing the player's score and minimizing the opponent's outcome."
                },
                {
                    "question": "What optimization technique prunes branches in a Minimax search tree that cannot possibly influence the final decision?",
                    "options": ["Alpha-Beta Pruning", "Dropout", "Gradient Descent", "L1 Regularization"],
                    "answer": "Alpha-Beta Pruning",
                    "topic": "Game Playing",
                    "explanation": "Alpha-Beta pruning tracks the best alternatives for Max (alpha) and Min (beta), cutting off subtrees once a branch is proven suboptimal."
                },
                {
                    "question": "Which formulation tests whether a machine can exhibit human-equivalent intelligent conversational behavior?",
                    "options": ["Church-Turing Thesis", "The Turing Test", "Moore's Law", "Bellman Equation"],
                    "answer": "The Turing Test",
                    "topic": "AI Philosophy",
                    "explanation": "Proposed by Alan Turing in 1950, the Turing Test evaluates whether a human evaluator can distinguish between a computer and a human based on text conversation."
                }
            ]
        },
        "intermediate": {
            "concepts": ["Constraint Satisfaction Problems (CSP)", "Probabilistic Reasoning & Bayesian Networks", "Markov Decision Processes (MDP)", "Natural Language Processing (NLP) Foundations", "Computer Vision Feature Extractors"],
            "videos": [
                {"title": "Markov Decision Processes (MDP) Explained", "url": "https://www.youtube.com/watch?v=9g32v7bVQJY", "type": "video", "duration": "24m"},
                {"title": "Bayesian Networks Fundamentals in AI", "url": "https://www.youtube.com/watch?v=SkC8S3wuUnY", "type": "video", "duration": "28m"}
            ],
            "notes": [
                {"title": "Stanford CS221: Artificial Intelligence Principles", "url": "https://stanford-cs221.github.io/", "type": "notes", "summary": "Search, MDPs, reinforcement learning, logic, and probabilistic graphical models."},
                {"title": "NLP Basics: Tokenization, TF-IDF and Embeddings", "url": "https://huggingface.co/learn/nlp-course", "type": "pdf", "summary": "Text representations from bag-of-words to dense semantic vectors."}
            ],
            "project": "AI Sudoku Solver using Constraint Satisfaction (Backtracking + AC-3 Arc Consistency).",
            "quiz": [
                {
                    "question": "What does a Markov Decision Process (MDP) mathematically model?",
                    "options": ["Static database schemas", "Decision making in situations where outcomes are partly random and partly under the control of a decision maker", "Network packet routing exclusively", "Deterministic sorting of arrays"],
                    "answer": "Decision making in situations where outcomes are partly random and partly under the control of a decision maker",
                    "topic": "MDPs",
                    "explanation": "MDPs formalize sequential decision-making using states, actions, transition probabilities, and rewards satisfying the Markov property."
                },
                {
                    "question": "What is the core assumption of the Markov property in an MDP?",
                    "options": ["Future states depend only upon the current state and action, not the sequence of events that preceded it", "All actions have identical rewards", "The environment must never change", "States cannot be observed"],
                    "answer": "Future states depend only upon the current state and action, not the sequence of events that preceded it",
                    "topic": "Markov Property",
                    "explanation": "The Markov property states that the future is conditionally independent of the past given the present state."
                },
                {
                    "question": "Which algorithm ensures arc consistency in Constraint Satisfaction Problems (CSPs)?",
                    "options": ["AC-3 Algorithm", "Dijkstra's Algorithm", "K-Means", "PageRank"],
                    "answer": "AC-3 Algorithm",
                    "topic": "CSPs",
                    "explanation": "The AC-3 algorithm reduces variable domains by enforcing binary constraint consistency across arcs, speeding up backtracking search."
                },
                {
                    "question": "In Bayesian Networks, what does a directed edge from node A to node B represent?",
                    "options": ["A causes B deterministically", "Direct conditional dependency (B conditioned on parent A)", "A and B are mutually exclusive", "A loop in time"],
                    "answer": "Direct conditional dependency (B conditioned on parent A)",
                    "topic": "Bayesian Networks",
                    "explanation": "In a directed acyclic graph (DAG) representing a Bayesian Network, edges point from parents to children, defining conditional probability tables P(B|A)."
                },
                {
                    "question": "What technique converts words into dense continuous numerical vectors capturing semantic relationships (e.g., King - Man + Woman = Queen)?",
                    "options": ["One-Hot Encoding", "Word Embeddings (e.g., Word2Vec)", "ASCII Encoding", "Base64 Encoding"],
                    "answer": "Word Embeddings (e.g., Word2Vec)",
                    "topic": "NLP",
                    "explanation": "Word embeddings map vocabulary words to dense geometric vectors where semantically similar words sit close together in vector space."
                }
            ]
        },
        "advanced": {
            "concepts": ["Transformers Architecture (Self-Attention & Multi-Head Attention)", "Large Language Models (LLMs & Prompt Engineering)", "Reinforcement Learning (Q-Learning, Policy Gradients)", "Retrieval-Augmented Generation (RAG) & Vector Databases", "AI Ethics, Safety & Alignment"],
            "videos": [
                {"title": "Attention is All You Need - Transformer Neural Networks Explained", "url": "https://www.youtube.com/watch?v=TQQlZhbC5ps", "type": "video", "duration": "38m"},
                {"title": "Retrieval Augmented Generation (RAG) Explained Step by Step", "url": "https://www.youtube.com/watch?v=T-D1OfcDW1M", "type": "video", "duration": "22m"}
            ],
            "notes": [
                {"title": "The Illustrated Transformer by Jay Alammar", "url": "https://jalammar.github.io/illustrated-transformer/", "type": "notes", "summary": "Visual explanations of encoders, decoders, query/key/value matrices, and attention layers."},
                {"title": "Deep Q-Learning and Policy Gradient Foundations", "url": "https://spinningup.openai.com/", "type": "pdf", "summary": "OpenAI guide to deep reinforcement learning theory and algorithms."}
            ],
            "project": "End-to-End Enterprise Document Q&A System using LangChain, Vector Embeddings (Chroma/FAISS), and RAG pipeline.",
            "quiz": [
                {
                    "question": "What revolutionary mechanism introduced in the paper 'Attention Is All You Need' eliminated the need for recurrent connections in NLP?",
                    "options": ["Convolutional filtering", "Self-Attention Mechanism", "Batch Normalization", "Genetic Mutations"],
                    "answer": "Self-Attention Mechanism",
                    "topic": "Transformers",
                    "explanation": "Self-attention computes dynamic weights between every pair of tokens in a sequence simultaneously, allowing massive parallelism over RNNs."
                },
                {
                    "question": "In the scaled dot-product attention formula Attention(Q, K, V) = softmax(QK^T / sqrt(d_k)) * V, what do Q, K, and V stand for?",
                    "options": ["Quantization, Kernels, Values", "Queries, Keys, and Values", "Quality, Knowledge, Validation", "Queue, Key, Variable"],
                    "answer": "Queries, Keys, and Values",
                    "topic": "Attention Mechanism",
                    "explanation": "Tokens are projected into Query, Key, and Value vectors derived by analogy from information retrieval databases."
                },
                {
                    "question": "What is the primary role of Retrieval-Augmented Generation (RAG) in LLM applications?",
                    "options": ["To train base foundational LLMs from scratch", "To retrieve relevant external context from a knowledge base and provide it to the LLM prompt to ground responses", "To compress model weights onto mobile phones", "To translate Python code into C++ automatically"],
                    "answer": "To retrieve relevant external context from a knowledge base and provide it to the LLM prompt to ground responses",
                    "topic": "RAG",
                    "explanation": "RAG retrieves domain-specific documents using semantic vector similarity and feeds them into the prompt, preventing hallucinations and keeping facts updated."
                },
                {
                    "question": "What is the key update equation in Q-Learning?",
                    "options": ["Bellman Equation for Q-values: Q(s,a) = Q(s,a) + alpha * [r + gamma * max Q(s',a') - Q(s,a)]", "Linear Regression formula: y = mx + b", "Pythagorean distance formula", "Entropy equation: -sum(p log p)"],
                    "answer": "Bellman Equation for Q-values: Q(s,a) = Q(s,a) + alpha * [r + gamma * max Q(s',a') - Q(s,a)]",
                    "topic": "Reinforcement Learning",
                    "explanation": "Temporal Difference Q-learning updates action-values towards the target reward plus discounted optimal future value using the Bellman equation."
                },
                {
                    "question": "What does RLHF stand for in aligning Large Language Models to human preferences?",
                    "options": ["Recursive Loop High Frequency", "Reinforcement Learning from Human Feedback", "Robust Linear Hyperparameter Filtering", "Random Logic Heuristic Formulation"],
                    "answer": "Reinforcement Learning from Human Feedback",
                    "topic": "AI Alignment",
                    "explanation": "RLHF trains a reward model based on human comparisons and uses reinforcement learning (e.g. PPO) to fine-tune the LLM to be helpful, honest, and harmless."
                }
            ]
        }
    },

    "Cloud Computing": {
        "beginner": {
            "concepts": ["Cloud Service Models (IaaS, PaaS, SaaS)", "Cloud Deployment Models (Public, Private, Hybrid, Multi-Cloud)", "Virtualization & Cloud Datacenters", "Core Cloud Storage (Object, Block, File)", "Basic Cloud Security (IAM, Shared Responsibility Model)"],
            "videos": [
                {"title": "Cloud Computing In 6 Minutes", "url": "https://www.youtube.com/watch?v=M988_fsOSWo", "type": "video", "duration": "6m 10s"},
                {"title": "AWS Certified Cloud Practitioner Full Course", "url": "https://www.youtube.com/watch?v=SOTamWNgDKc", "type": "video", "duration": "3h 50m"}
            ],
            "notes": [
                {"title": "AWS Cloud Practitioner Essentials Guide", "url": "https://aws.amazon.com/certification/certified-cloud-practitioner/", "type": "notes", "summary": "Cloud fundamentals, global infrastructure, availability zones, and core services."},
                {"title": "Shared Responsibility Model Guide", "url": "https://aws.amazon.com/compliance/shared-responsibility-model/", "type": "pdf", "summary": "Security OF the cloud (vendor) vs Security IN the cloud (customer)."}
            ],
            "project": "Static Website Hosting on Cloud Object Storage (S3) with CDN (CloudFront) and Custom Domain.",
            "quiz": [
                {
                    "question": "Which cloud service model provides virtual machines, networking, and raw storage where the user manages the OS and runtime?",
                    "options": ["SaaS (Software as a Service)", "PaaS (Platform as a Service)", "IaaS (Infrastructure as a Service)", "FaaS (Function as a Service)"],
                    "answer": "IaaS (Infrastructure as a Service)",
                    "topic": "Cloud Models",
                    "explanation": "IaaS (e.g., AWS EC2, Azure VMs) provides raw compute infrastructure where the customer configures the OS, runtime, and software."
                },
                {
                    "question": "According to the Cloud Shared Responsibility Model, who is responsible for physical datacenter security?",
                    "options": ["The customer", "The cloud provider (e.g., AWS/GCP/Azure)", "The internet service provider", "The local municipality"],
                    "answer": "The cloud provider (e.g., AWS/GCP/Azure)",
                    "topic": "Security",
                    "explanation": "The cloud service provider is responsible for security OF the cloud, including physical security of facilities, hardware, and hypervisors."
                },
                {
                    "question": "What type of cloud storage organizes data as discrete objects with metadata and unique identifiers (e.g., Amazon S3, Google Cloud Storage)?",
                    "options": ["Block Storage", "Object Storage", "File Storage", "Tape Backup"],
                    "answer": "Object Storage",
                    "topic": "Storage",
                    "explanation": "Object storage stores unstructured files as objects with unique keys and metadata, accessible via HTTP APIs."
                },
                {
                    "question": "What is an Availability Zone (AZ) in major cloud providers?",
                    "options": ["An entire continent's data traffic", "One or more discrete datacenters with redundant power and networking within a geographic Region", "A single physical rack of servers", "A virtual private network connection"],
                    "answer": "One or more discrete datacenters with redundant power and networking within a geographic Region",
                    "topic": "Infrastructure",
                    "explanation": "An AZ consists of one or more physical datacenters located within a region, engineered to be isolated from failures in other AZs."
                },
                {
                    "question": "Which cloud identity service manages user credentials, roles, and fine-grained access policies?",
                    "options": ["DNS", "IAM (Identity and Access Management)", "CDN", "VPC"],
                    "answer": "IAM (Identity and Access Management)",
                    "topic": "IAM",
                    "explanation": "IAM controls authentication and authorization, defining which users and services can access which cloud resources."
                }
            ]
        },
        "intermediate": {
            "concepts": ["Virtual Private Cloud (VPC, Subnets, Route Tables, NAT Gateways)", "Auto Scaling & Elastic Load Balancing (ALB/NLB)", "Serverless Compute (AWS Lambda, Cloud Functions)", "Managed Databases (RDS, DynamoDB, Cloud SQL)", "Container Orchestration with Kubernetes (EKS/GKE)"],
            "videos": [
                {"title": "AWS VPC Masterclass: Subnets, Gateways, Route Tables", "url": "https://www.youtube.com/watch?v=jZbb6ZQq3eU", "type": "video", "duration": "45m"},
                {"title": "Serverless Architecture and AWS Lambda Crash Course", "url": "https://www.youtube.com/watch?v=eOBq__h4OJ4", "type": "video", "duration": "30m"}
            ],
            "notes": [
                {"title": "Kubernetes Official Concepts Guide", "url": "https://kubernetes.io/docs/concepts/", "type": "notes", "summary": "Pods, Deployments, Services, Ingress, and ReplicaSets architecture."},
                {"title": "Building Highly Available Cloud Architectures", "url": "https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/", "type": "pdf", "summary": "Multi-AZ failover, auto scaling groups, and health checks."}
            ],
            "project": "Scalable Multi-Tier Web Application deployed on AWS ECS/EKS with Auto-Scaling, Application Load Balancer, and Managed RDS Database.",
            "quiz": [
                {
                    "question": "What is the primary role of an Application Load Balancer (ALB) in cloud architecture?",
                    "options": ["Encrypts hard drives on virtual machines", "Distributes incoming Layer 7 HTTP/HTTPS traffic across multiple target instances", "Replaces DNS servers", "Performs database backups"],
                    "answer": "Distributes incoming Layer 7 HTTP/HTTPS traffic across multiple target instances",
                    "topic": "Load Balancing",
                    "explanation": "ALBs operate at OSI Layer 7, inspecting request paths and headers to route traffic among healthy targets."
                },
                {
                    "question": "In a custom Cloud VPC, what component allows instances in a private subnet to access the internet while preventing incoming internet connections?",
                    "options": ["Internet Gateway", "NAT Gateway", "Customer Gateway", "VPC Peering Connection"],
                    "answer": "NAT Gateway",
                    "topic": "VPC Networking",
                    "explanation": "A NAT Gateway in a public subnet allows outbound internet access for private subnet workloads while blocking unsolicited inbound connections."
                },
                {
                    "question": "What is the key characteristic of Serverless compute like AWS Lambda or Google Cloud Functions?",
                    "options": ["Servers do not exist anywhere in the world", "Code executes in response to events, automatically scales, and charges only for execution duration", "Instances must run continuously 24/7", "Users must configure operating system kernel updates"],
                    "answer": "Code executes in response to events, automatically scales, and charges only for execution duration",
                    "topic": "Serverless",
                    "explanation": "Serverless platforms abstract infrastructure, provisioning resources on-demand per event invocation with zero idle costs."
                },
                {
                    "question": "What is the smallest deployable computing unit in Kubernetes?",
                    "options": ["Node", "Pod", "Cluster", "Container Registry"],
                    "answer": "Pod",
                    "topic": "Kubernetes",
                    "explanation": "A Pod encapsulates one or more containers sharing network namespaces and storage volumes."
                },
                {
                    "question": "How does an Auto Scaling Group maintain high availability during traffic spikes?",
                    "options": ["By increasing CPU clock speed in real time", "By dynamically launching additional instance replicas according to scaling policies and metrics", "By rejecting all new user connections", "By rebooting physical hypervisors"],
                    "answer": "By dynamically launching additional instance replicas according to scaling policies and metrics",
                    "topic": "Auto Scaling",
                    "explanation": "Auto Scaling monitors metrics like CPU utilization and adds or removes VM/container instances dynamically."
                }
            ]
        },
        "advanced": {
            "concepts": ["Infrastructure as Code (Terraform, CloudFormation)", "GitOps & CI/CD Cloud Delivery Pipelines", "Cloud Cost Optimization & FinOps", "Disaster Recovery Architectures (Pilot Light, Warm Standby, Multi-Region Active-Active)", "Zero Trust Cloud Architecture & Service Mesh (Istio)"],
            "videos": [
                {"title": "Terraform Course - Automate Your AWS Cloud Infrastructure", "url": "https://www.youtube.com/watch?v=SLB_c_wBDj8", "type": "video", "duration": "2h 10m"},
                {"title": "Multi-Region Cloud Architecture & Disaster Recovery", "url": "https://www.youtube.com/watch?v=4sE_5G_v_7Q", "type": "video", "duration": "35m"}
            ],
            "notes": [
                {"title": "HashiCorp Terraform Documentation", "url": "https://developer.hashicorp.com/terraform/docs", "type": "notes", "summary": "Declarative configuration, state management, modules, and providers."},
                {"title": "AWS Well-Architected Framework: Reliability Pillar", "url": "https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html", "type": "pdf", "summary": "Recovery Time Objective (RTO), Recovery Point Objective (RPO), and fault-tolerant patterns."}
            ],
            "project": "Multi-Region Disaster Recovery Terraform Suite with automated CI/CD pipeline, Istio Service Mesh, and Prometheus monitoring.",
            "quiz": [
                {
                    "question": "What is the primary benefit of Infrastructure as Code (IaC) tools like Terraform?",
                    "options": ["Replaces application programming languages", "Enables reproducible, version-controlled, and automated provisioning of cloud resources through declarative code", "Lowers internet bandwidth costs", "Prevents all software bugs"],
                    "answer": "Enables reproducible, version-controlled, and automated provisioning of cloud resources through declarative code",
                    "topic": "IaC",
                    "explanation": "Terraform and IaC define cloud infrastructure as code, allowing reviewable, repeatable, and idempotent deployments."
                },
                {
                    "question": "In disaster recovery planning, what does RPO (Recovery Point Objective) measure?",
                    "options": ["The maximum acceptable duration of system downtime", "The maximum acceptable amount of data loss measured in time", "The monetary cost of replacing servers", "The speed of the network connection"],
                    "answer": "The maximum acceptable amount of data loss measured in time",
                    "topic": "Disaster Recovery",
                    "explanation": "RPO defines the maximum age of data that must be recovered from backup storage after a disaster (data loss tolerance)."
                },
                {
                    "question": "What is the function of a Service Mesh (e.g., Istio, Linkerd) in a microservices architecture?",
                    "options": ["Manages service-to-service communication, mTLS encryption, traffic routing, and observability", "Builds Docker container images", "Generates user interface layouts", "Indexes database tables"],
                    "answer": "Manages service-to-service communication, mTLS encryption, traffic routing, and observability",
                    "topic": "Service Mesh",
                    "explanation": "A service mesh injects sidecar proxies to transparently enforce mTLS, load balancing, circuit breaking, and telemetry."
                },
                {
                    "question": "What does a 'Multi-Region Active-Active' cloud architecture provide?",
                    "options": ["Saves money by using only one server", "Serves traffic simultaneously from multiple distinct geographical regions with continuous synchronization and near-zero RTO", "Eliminates the need for databases", "Runs code on customer laptops"],
                    "answer": "Serves traffic simultaneously from multiple distinct geographical regions with continuous synchronization and near-zero RTO",
                    "topic": "High Availability",
                    "explanation": "Active-Active runs live processing across multiple regions simultaneously so that failure of an entire region causes no disruption."
                },
                {
                    "question": "What is the core principle of a Zero Trust security architecture in the cloud?",
                    "options": ["Trust everyone inside the corporate network perimeter", "Never trust, always verify: authenticate and authorize every request regardless of origin", "Disable all firewalls and passwords", "Encrypt data only on weekends"],
                    "answer": "Never trust, always verify: authenticate and authorize every request regardless of origin",
                    "topic": "Cloud Security",
                    "explanation": "Zero Trust assumes threats exist inside and outside perimeters, requiring strict identity verification and least-privilege access for all transactions."
                }
            ]
        }
    },

    "Cybersecurity": {
        "beginner": {
            "concepts": ["CIA Triad (Confidentiality, Integrity, Availability)", "Common Cyber Attacks (Phishing, Malware, Ransomware)", "Authentication vs Authorization (MFA, Passwords)", "Symmetric vs Asymmetric Cryptography basics", "Basic Network Defense (Firewalls, Antivirus, VPN)"],
            "videos": [
                {"title": "Cybersecurity in 7 Minutes", "url": "https://www.youtube.com/watch?v=inWWhr5tnEA", "type": "video", "duration": "7m 25s"},
                {"title": "Cryptography Explained: Symmetric vs Asymmetric", "url": "https://www.youtube.com/watch?v=AQDCe585Lnc", "type": "video", "duration": "14m"}
            ],
            "notes": [
                {"title": "NIST Cybersecurity Framework Fundamentals", "url": "https://www.nist.gov/cyberframework", "type": "notes", "summary": "Identify, Protect, Detect, Respond, and Recover core functions."},
                {"title": "SANS Security Awareness Guide", "url": "https://www.sans.org/security-awareness-training/", "type": "pdf", "summary": "Social engineering, phishing defenses, and password management best practices."}
            ],
            "project": "Symmetric/Asymmetric File Encryption & Integrity Verification tool in Python using cryptography library.",
            "quiz": [
                {
                    "question": "What three core principles form the foundation of information security in the CIA Triad?",
                    "options": ["Control, Inspection, Auditing", "Confidentiality, Integrity, Availability", "Computers, Internet, Algorithms", "Classification, Isolation, Authorization"],
                    "answer": "Confidentiality, Integrity, Availability",
                    "topic": "CIA Triad",
                    "explanation": "The CIA Triad comprises Confidentiality (data privacy), Integrity (data accuracy/tamper resistance), and Availability (authorized access)."
                },
                {
                    "question": "What is the primary difference between symmetric and asymmetric encryption?",
                    "options": ["Symmetric uses the same key for encryption and decryption; asymmetric uses a public/private key pair", "Symmetric cannot be decrypted", "Asymmetric is much faster than symmetric", "Symmetric does not use mathematics"],
                    "answer": "Symmetric uses the same key for encryption and decryption; asymmetric uses a public/private key pair",
                    "topic": "Cryptography",
                    "explanation": "Symmetric ciphers (e.g. AES) share one secret key; asymmetric systems (e.g. RSA) use mathematically linked public and private keys."
                },
                {
                    "question": "What type of attack deceives users into revealing sensitive credentials or downloading malicious payloads by masquerading as a trustworthy entity?",
                    "options": ["Phishing", "DDoS", "Buffer Overflow", "SYN Flood"],
                    "answer": "Phishing",
                    "topic": "Social Engineering",
                    "explanation": "Phishing relies on social engineering, spoofing reputable sources in emails or messages to steal credentials or implant malware."
                },
                {
                    "question": "What security mechanism requires users to provide two or more verification factors to gain account access?",
                    "options": ["Single Sign-On (SSO)", "Multi-Factor Authentication (MFA)", "Passwordless hashing", "Symmetric decryption"],
                    "answer": "Multi-Factor Authentication (MFA)",
                    "topic": "Authentication",
                    "explanation": "MFA requires factors from different categories: something you know (password), something you have (security key/phone), or something you are (biometrics)."
                },
                {
                    "question": "What cryptographic function produces a fixed-size string from an arbitrary input that cannot be reversed?",
                    "options": ["Cryptographic Hash Function (e.g., SHA-256)", "Symmetric Cipher", "Asymmetric Decryption", "Base64 Encoder"],
                    "answer": "Cryptographic Hash Function (e.g., SHA-256)",
                    "topic": "Hashing",
                    "explanation": "Cryptographic hashes are one-way deterministic functions that verify integrity; reversing the output to find input is computationally infeasible."
                }
            ]
        },
        "intermediate": {
            "concepts": ["Web Application Security (OWASP Top 10: SQLi, XSS, CSRF, IDOR)", "Network Penetration Testing & Port Scanning (Nmap, Wireshark)", "Public Key Infrastructure (PKI) & Digital Certificates", "Incident Response & Security Information and Event Management (SIEM)", "Vulnerability Scanning & Metasploit basics"],
            "videos": [
                {"title": "SQL Injection Attack and Prevention Tutorial", "url": "https://www.youtube.com/watch?v=ciNHn38EyRc", "type": "video", "duration": "20m"},
                {"title": "Network Scanning with Nmap Tutorial", "url": "https://www.youtube.com/watch?v=4t4kBkMsDbQ", "type": "video", "duration": "32m"}
            ],
            "notes": [
                {"title": "OWASP Juice Shop Vulnerability Walkthroughs", "url": "https://owasp.org/www-project-juice-shop/", "type": "notes", "summary": "Hands-on demonstrations of broken access control, injection, and security misconfigurations."},
                {"title": "SANS Incident Handler's Handbook", "url": "https://www.sans.org/white-papers/33393/", "type": "pdf", "summary": "Preparation, identification, containment, eradication, recovery, and lessons learned."}
            ],
            "project": "Vulnerability Scanner and Audit Reporting Tool for detecting open ports and missing HTTP security headers.",
            "quiz": [
                {
                    "question": "What is the most effective defense against SQL Injection attacks?",
                    "options": ["Client-side JavaScript string matching", "Parameterized queries / Prepared statements", "Hiding database error messages only", "Using non-standard SQL ports"],
                    "answer": "Parameterized queries / Prepared statements",
                    "topic": "Web Security",
                    "explanation": "Parameterized queries separate SQL code from untrusted data parameters, ensuring user input is never interpreted as executable SQL."
                },
                {
                    "question": "What tool is the industry standard for network discovery and security vulnerability port scanning?",
                    "options": ["Nmap", "Wireshark", "Photoshop", "Git"],
                    "answer": "Nmap",
                    "topic": "Penetration Testing",
                    "explanation": "Nmap scans networks, probes open ports, identifies running services and versions, and detects operating system fingerprints."
                },
                {
                    "question": "What is an Insecure Direct Object Reference (IDOR)?",
                    "options": ["A hardware power failure", "A flaw where an application provides direct access to objects based on user-supplied input without authorization checks", "An invalid SSL certificate", "A memory leak in C code"],
                    "answer": "A flaw where an application provides direct access to objects based on user-supplied input without authorization checks",
                    "topic": "OWASP Top 10",
                    "explanation": "IDOR occurs when an application uses client-controlled input (like /account?id=102) to access an object directly without validating access rights."
                },
                {
                    "question": "What is the purpose of a SIEM (Security Information and Event Management) system?",
                    "options": ["To compile C programs", "To aggregate, correlate, and analyze log data across enterprise systems for threat detection", "To replace all firewall appliances", "To generate marketing emails"],
                    "answer": "To aggregate, correlate, and analyze log data across enterprise systems for threat detection",
                    "topic": "SIEM",
                    "explanation": "SIEM tools (e.g. Splunk, Elastic Security) ingest logs across hosts, firewalls, and servers to detect anomalies and alerts."
                },
                {
                    "question": "What does a Digital Certificate (X.509) prove to a client connecting over HTTPS?",
                    "options": ["That the website is hosted in the United States", "That the public key belongs to the domain verified by a trusted Certificate Authority (CA)", "That the website code contains zero vulnerabilities", "That the client has administrator permissions"],
                    "answer": "That the public key belongs to the domain verified by a trusted Certificate Authority (CA)",
                    "topic": "PKI",
                    "explanation": "A CA signs the server's public key certificate, verifying the binding between the cryptographic key and the domain name."
                }
            ]
        },
        "advanced": {
            "concepts": ["Binary Exploitation & Memory Safety (Buffer Overflows, ROP Chains)", "Reverse Engineering & Malware Analysis (Ghidra, IDA Pro)", "Threat Hunting & Advanced Persistent Threats (APTs)", "Zero-Day Exploits & Fuzzing (AFL)", "Defensive Engineering & DevSecOps (SAST, DAST, Container Hardening)"],
            "videos": [
                {"title": "Buffer Overflow Vulnerability Explained with Memory Diagrams", "url": "https://www.youtube.com/watch?v=1S0aBV-Waeo", "type": "video", "duration": "28m"},
                {"title": "Reverse Engineering Malware with Ghidra for Beginners", "url": "https://www.youtube.com/watch?v=fTGTnrgjuGA", "type": "video", "duration": "45m"}
            ],
            "notes": [
                {"title": "MITRE ATT&CK Enterprise Matrix", "url": "https://attack.mitre.org/", "type": "notes", "summary": "Tactics, Techniques, and Procedures (TTPs) used by real-world advanced cyber adversaries."},
                {"title": "Smashing The Stack For Fun And Profit (Classic Phrack 49)", "url": "http://phrack.org/issues/49/14.html", "type": "pdf", "summary": "Foundational stack frame structure, return address overwrite, and shellcode execution."}
            ],
            "project": "Automated DevSecOps Pipeline with SAST, Dependency Scanning, Secret Detection, and Docker Image Hardening.",
            "quiz": [
                {
                    "question": "What mechanism does Address Space Layout Randomization (ASLR) provide to defend against memory corruption exploits?",
                    "options": ["Encrypts memory in the CPU cache", "Randomizes the memory address space locations of stack, heap, and libraries on execution", "Disables all pointers in C++", "Quarantines suspicious files automatically"],
                    "answer": "Randomizes the memory address space locations of stack, heap, and libraries on execution",
                    "topic": "Exploit Mitigations",
                    "explanation": "ASLR makes it difficult for an attacker to reliably predict target memory addresses (such as injected shellcode or library functions)."
                },
                {
                    "question": "What is Return-Oriented Programming (ROP) used for by exploit developers?",
                    "options": ["To bypass Non-Executable Stack (DEP/NX) protection by chaining existing code snippets ('gadgets') ending in RET instructions", "To write recursive functions cleanly", "To optimize database queries", "To reverse engineer JavaScript bundles"],
                    "answer": "To bypass Non-Executable Stack (DEP/NX) protection by chaining existing code snippets ('gadgets') ending in RET instructions",
                    "topic": "Binary Exploitation",
                    "explanation": "When the stack is non-executable (NX/DEP), ROP chains existing instructions already in executable memory to execute arbitrary logic."
                },
                {
                    "question": "What is the MITRE ATT&CK framework widely used for in cybersecurity?",
                    "options": ["A programming language for security scripts", "A globally accessible knowledge base of adversary tactics, techniques, and procedures (TTPs)", "A certification exam for network cables", "An automated firewall appliance"],
                    "answer": "A globally accessible knowledge base of adversary tactics, techniques, and procedures (TTPs)",
                    "topic": "Threat Intelligence",
                    "explanation": "MITRE ATT&CK categorizes real-world adversary behaviors across lifecycle phases from initial access to exfiltration."
                },
                {
                    "question": "What is the difference between Static Application Security Testing (SAST) and Dynamic Application Security Testing (DAST)?",
                    "options": ["SAST analyzes source code without executing it; DAST tests the running application from the outside", "DAST analyzes source code; SAST tests compiled binaries", "SAST requires physical hardware access", "DAST can only find syntax errors"],
                    "answer": "SAST analyzes source code without executing it; DAST tests the running application from the outside",
                    "topic": "DevSecOps",
                    "explanation": "SAST examines source code at rest for known vulnerability patterns; DAST probes a running application in dynamic runtime."
                },
                {
                    "question": "What is 'fuzzing' in security vulnerability research?",
                    "options": ["Compressing log files", "Automated software testing that feeds semi-random, malformed, or unexpected inputs to discover crashes and memory leaks", "A technique to brute force passwords", "Cleaning malware from hard drives"],
                    "answer": "Automated software testing that feeds semi-random, malformed, or unexpected inputs to discover crashes and memory leaks",
                    "topic": "Vulnerability Research",
                    "explanation": "Fuzz testing (e.g. AFL, libFuzzer) generates permutations of inputs to trigger unhandled exceptions, memory errors, and zero-day vulnerabilities."
                }
            ]
        }
    }
}

if __name__ == '__main__':
    with open('learning_database.json', 'w', encoding='utf-8') as f:
        json.dump(DATABASE, f, indent=2, ensure_ascii=False)
    print(f'Successfully built learning_database.json with {len(DATABASE)} subjects.')
