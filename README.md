# 🧵 Threads & 🌐 Requests — My Python Networking Playground

Welcome to my little **learning lab**.
This repository is where I experiment with Python modules that are heavily used in **networking, automation, and cybersecurity tooling**.

Right now the focus is on:

* **Threading** → running tasks concurrently
* **Requests** → interacting with the web through HTTP

As I continue learning, I’ll keep pushing more experiments and mini-tools here. This repo will basically grow alongside my Python journey.

---

## 🚀 Why This Repo Exists

Instead of only reading documentation, I prefer to **learn by building things**.

So this repo is where I:

* break things
* test concepts
* write small tools
* understand how things work under the hood

You might see messy experiments, quick scripts, or evolving tools — that's intentional. This is **learning in public**.

---

## 🧵 Threading (Concurrency Experiments)

In this section I’m exploring how Python handles **concurrent tasks**.

Topics I'm experimenting with:

* Creating threads
* Running multiple tasks simultaneously
* Thread pools
* Performance improvements in network tools
* Race conditions and synchronization
* Locks and thread safety

Example idea:

Scanning many ports **simultaneously instead of one-by-one**.

```python
from concurrent.futures import ThreadPoolExecutor
```

This drastically improves the speed of tools that depend on **network I/O**.

---

## 🌐 Requests Module

The `requests` module makes interacting with web servers simple and powerful.

Things I'm learning here:

* Sending **GET / POST requests**
* Handling **HTTP responses**
* Understanding **status codes**
* Working with **headers, cookies, and sessions**
* Handling **timeouts and errors**
* Building scripts that interact with web APIs

Example snippet:

```python
import requests

response = requests.get("https://example.com")
print(response.status_code)
```

Simple, but incredibly powerful for automation and recon tools.

---

## 📚 What’s Coming Next

As I keep studying Python and cybersecurity concepts, this repo will grow with new modules and ideas.

Future areas I want to explore:

* Socket programming
* Async networking
* Web scraping
* API probing
* Packet manipulation
* Network automation
* Security tooling

Expect **many more scripts and experiments** soon.

---

## ⚠️ Disclaimer

All code in this repository is written **for learning and educational purposes only**.

---

## 🧠 Learning Philosophy

> The best way to understand something is to build it.

So that’s exactly what I’m doing here.

---

## ⭐ If You’re Learning Too

Feel free to explore the code, experiment with it, and break it like I do.

We learn faster when we build things.

---

More updates coming as I dive deeper into Python. 🚀
