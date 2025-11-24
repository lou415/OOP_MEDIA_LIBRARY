# Python Media Library
A command-line application for tracking books, movies, games, and other media using object-oriented programming principles in Python.

This project was created to demonstrate clean OOP architecture including inheritance, encapsulation, composition, and modular design.
It is structured to be beginner-friendly while still showcasing professional coding practices.
--- 
# Features:
* Add different types of media (books, movies, games, etc.)

* Update completion status (planned, in progress, completed)

* Add and update ratings

* View all items or filter them

* Save and load your collection using a file

* Extensible design that allows new media types to be added easily
---
# OOP Concepts demonstrated:
* **Inheritance: Book, Movie, and Game classes extend a shared MediaItem base class**

* **Encapsulation: Restricted access to internal attributes using the @property decorator**

* **Polymorphism: Shared interfaces and overridden behaviors for different media types**

* **Composition: A Library class that manages and organizes media items**

* **Clean Architecture: Separation of models, storage logic, and CLI interaction**

* **Dunder methods: Helpful string representations and object behaviors**

# Here's a look at the project structure, which demonstrates a professional development, even though it's a beginner project.
---
media_project/
│
├── src/
│   ├── models/
│   │   ├── media_item.py
│   │   ├── book.py
│   │   ├── movie.py
│   │   └── game.py
│   │
│   ├── library.py
│   ├── storage.py
│   └── cli.py
│
├── tests/
│   └── test_basic.py
│
├── README.md
└── requirements.txt
---
# How to run the project
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name

python3 -m venv venv
source venv/bin/activate

python3 src/cli.py

# CONTACT ME!
* [GitHub](https://github.com/lou415?tab=repositories) 
* [LinkedIn](luisortega415)
