# **SearXNG Revolver**

## **Requirements**

* **OS:** WSL2 or Linux
* **Container Runtime:** Docker (with Docker Compose)
* **Testing:** Python 3 (to run the test harness)

---

## **Description**

The **SearXNG Revolver** was designed to solve the problem of hitting rate limits during heavy LLM prompt testing. The SearXNG engine runs on top of other search engines—in this instance, **Google**, **DuckDuckGo**, **Yahoo**, and **Bing** (with search API keys, it can run on many more). By default, SearXNG queries all configured search engines in parallel, which won’t do much good if your LLM prompt testing exhausts all four rate limits at once.

The core idea here is similar to what Richard Gatling had in mind—only the culprit in this case isn't a single barrel overheating from rapid fire, but search endpoints hitting rate limits. The redistribution of resources to save time and money is an age-old problem, and how it is solved depends on the business and strategy required. This repository is meant purely as a **proof-of-concept demonstration** and serves as a single component in a larger architecture combining LLMs and MCP servers for web scraping.

#### **Key Benefits & Architecture**
* **Rate-Limit Reduction:** Rotating through 4 different search engines one at a time cuts your per-engine rate limit load to 1/4th.
* **API Cost Optimization:** If you already have search API keys, you can integrate engines without keys to stretch free tiers and significantly reduce overall API usage rates.
* **Proxy & Failover Routing:** The SearXNG Revolver is built into the official SearXNG Docker image (`docker.io/searxng/searxng:latest`). It starts up as a proxy server before passing control over to SearXNG. It listens on port **`8081`** and programmatically routes query calls to SearXNG on port **`8080`** using a single search engine criterion per request.

> **Source Code Availability:** The source code for SearXNG Revolver resides in a private repository where it can be viewed by Bokken LLC employees, collaborators, and prospective clients. The Docker image contains the compiled binary version of that same source code.

---

## **Instructions**

#### **1. Start the Container Image**
Run the following command in the repository root:

```bash
sudo docker compose up -d
```

#### **2. Run the Test Harness**
Execute the Python validation script to verify engine rotation and failover:

```bash
python3 python3 test_searxng_revolver.py
```
#### **Expected Output**
```text
jesse@Jesse4:~/SearxngGatlingGun$  python3 test_searxng_revolver.py
Testing revolver at http://localhost:8081/search with 5 queries...

================================================================================
[1/5] PASS | Query: 'linux kernel architecture'
      Engine(s): ['bing'] | Total Hits: 10 | Time: 0.26s
--------------------------------------------------------------------------------
   1. Download Linux | Linux.org
      https://www.linux.org/pages/download/
   2. Linux - Wikipedia
      https://en.wikipedia.org/wiki/Linux
   3. Linux.org
      https://www.linux.org/
   4. Download Linux Mint 22.3 - Linux Mint
      https://www.linuxmint.com/download.php
   5. What is Linux? - Linux.com
      https://www.linux.com/what-is-linux/
   6. Download - Get Ubuntu
      https://ubuntu.com/download
   7. Linux+ Certification V8 | CompTIA
      https://www.comptia.org/en-us/certifications/linux/
   8. Home - Linux Mint
      https://www.linuxmint.com/
   9. Linux Tutorial - GeeksforGeeks
      https://www.geeksforgeeks.org/linux-unix/linux-tutorial/
  10. List of Linux distributions - Wikipedia
      https://en.wikipedia.org/wiki/List_of_Linux_distributions

================================================================================
[2/5] PASS | Query: 'python asyncio event loop'
      Engine(s): ['google cse'] | Total Hits: 20 | Time: 0.90s
--------------------------------------------------------------------------------
   1. Event loop — Python 3.15.3 documentation
      https://docs.python.org/3/library/asyncio-eventloop.html
   2. Asyncio Architecture in Python: Event Loops, Tasks, and Futures ...
      https://dev.to/imsushant12/asyncio-architecture-in-python-event-loops-tasks-and-futures-explained-4pn3
   3. Understanding Python's asyncio: A Deep Dive into the Event Loop
      https://medium.com/delivus/understanding-pythons-asyncio-a-deep-dive-into-the-event-loop-89a6c5acbc84
   4. Python's asyncio: A Hands-On Walkthrough
      https://realpython.com/async-io-python/
   5. Asyncio Finally Explained: What the Event Loop Really Does
      https://www.youtube.com/watch?v=RIVcqT2OGPA
   6. How to Build Asyncio Event Loops in Python - OneUptime
      https://oneuptime.com/blog/post/2026-01-30-how-to-build-asyncio-event-loops-in-python/view
   7. Asyncio Event Loops Tutorial - TutorialEdge.net
      https://tutorialedge.net/python/concurrency/asyncio-event-loops-tutorial/
   8. asyncio — Asynchronous I/O — Python 3.15.3 documentation
      https://docs.python.org/3/library/asyncio.html
   9. When to use asyncio.get_running_loop() vs asyncio.get_event_loop ...
      https://stackoverflow.com/questions/65206110/when-to-use-asyncio-get-running-loop-vs-asyncio-get-event-loop
  10. Asyncio Explained: Event Loop & Tasks (Python 2026 Tutorial)
      https://www.youtube.com/watch?v=TUBL6rDSNvM
  ... (10 more hits)

================================================================================
[3/5] PASS | Query: 'kubernetes k3s networking'
      Engine(s): ['bing'] | Total Hits: 10 | Time: 0.17s
--------------------------------------------------------------------------------
   1. Kubernetes
      https://kubernetes.io/
   2. Kubernetes Documentation
      https://kubernetes.io/docs/home/
   3. Kubernetes - Wikipedia
      https://en.wikipedia.org/wiki/Kubernetes
   4. Introduction to Kubernetes (K8s) - GeeksforGeeks
      https://www.geeksforgeeks.org/devops/introduction-to-kubernetes-k8s/
   5. GitHub - kubernetes/kubernetes: Production-Grade Container …
      https://github.com/kubernetes/kubernetes
   6. What is Kubernetes? - Red Hat
      https://www.redhat.com/en/topics/containers/what-is-kubernetes
   7. Kubernetes Tutorial - GeeksforGeeks
      https://www.geeksforgeeks.org/devops/kubernetes-tutorial/
   8. What Is Kubernetes? | Microsoft Azure
      https://azure.microsoft.com/en-us/resources/cloud-computing-dictionary/what-is-kubernetes/?msockid=19a526ec13706fea2bd33edf127a6e41
   9. What is Kubernetes? - Google Cloud
      https://cloud.google.com/learn/what-is-kubernetes
  10. What is Kubernetes? - IBM
      https://www.ibm.com/think/topics/kubernetes

================================================================================
[4/5] PASS | Query: 'docker multi stage build'
      Engine(s): ['yahoo'] | Total Hits: 7 | Time: 0.52s
--------------------------------------------------------------------------------
   1. Multi-stage builds | Docker Docs
      https://docs.docker.com/build/building/multi-stage/
   2. Shrink your image with multi-stage builds | Docker Learn
      https://docs.docker.com/learn/content/shrink-your-image-with-multi-stage-builds/
   3. What is an Multistage Dockerfile? - GeeksforGeeks
      https://www.geeksforgeeks.org/devops/what-is-an-multistage-dockerfile/
   4. Multi-Stage Builds - Docker
      https://www.docker.com/blog/multi-stage-builds/
   5. How to Build Smaller Container Images: Docker Multi-Stage ...
      https://labs.iximiuz.com/tutorials/docker-multi-stage-builds
   6. Multi-stage Builds in Docker - DEV Community
      https://dev.to/godofgeeks/multi-stage-builds-in-docker-g4i
   7. How to Build Slim and Fast Docker Images with Multi-Stage Builds
      https://www.freecodecamp.org/news/build-slim-fast-docker-images-with-multi-stage-builds/

================================================================================
[5/5] PASS | Query: 'rust memory safety'
      Engine(s): ['google cse'] | Total Hits: 20 | Time: 0.26s
--------------------------------------------------------------------------------
   1. What does memory-safe *actually* mean : r/rust - Reddit
      https://www.reddit.com/r/rust/comments/1f59yz3/what_does_memorysafe_actually_mean/
   2. Memory safety in Rust - CS 242
      https://stanford-cs242.github.io/f18/lectures/05-1-rust-memory-safety.html
   3. Rust (programming language) - Wikipedia
      https://en.wikipedia.org/wiki/Rust_(programming_language)
   4. Rust (despite the common understanding) is not a memory-safe ...
      https://news.ycombinator.com/item?id=33820918
   5. Memory Safety for Skeptics - Communications of the ACM
      https://cacm.acm.org/practice/memory-safety-for-skeptics/
   6. LLM4C2Rust: Large Language Models for Automated Memory-Safe ...
      https://arxiv.org/abs/2604.15485
   7. Rust memory safety explained | InfoWorld
      https://www.infoworld.com/article/2336661/rust-memory-safety-explained.html
   8. Meet Safe and Unsafe - The Rustonomicon
      https://doc.rust-lang.org/nomicon/meet-safe-and-unsafe.html
   9. Memory Safety in Rust - AdaCore
      https://www.adacore.com/blog/memory-safety-in-rust
  10. Mastering Memory Safety: Rust's Defense Against Use After Free ...
      https://www.youtube.com/watch?v=70i8N-fqmeY
  ... (10 more hits)

================================================================================
Engines observed in order: ['bing', 'google cse', 'bing', 'yahoo', 'google cse']
Unique engines hit:        3/4
RESULT: PARTIAL/FAIL
  - Engines not hit (may have returned 0 results & failed over): ['duckduckgo']

--- Container [rotator] Logs ---
[rotator] Attempt 1/4: engine='yahoo' returned 0 results (parsing error), failing over to next least-recent engine...
[rotator] OK via engine='google cse' (20 results)
[rotator] Attempt 1/4: engine='duckduckgo' returned 0 results (CAPTCHA), failing over to next least-recent engine...
[rotator] OK via engine='bing' (10 results)
[rotator] OK via engine='yahoo' (7 results)
[rotator] OK via engine='google cse' (20 results)
```

> **Note:** When a search engine throws a CAPTCHA or returns zero results (as shown above with DuckDuckGo), the proxy server automatically fails over to the next least-recently-used engine in the queue.

---

## **License & Terms of Use**

**Copyright © 2026 Bokken LLC. All Rights Reserved.**

This repository is made public solely for technical demonstration purposes for prospective clients and collaborators evaluating local AI and business infrastructure solutions.

#### **Permitted Use**
You may view, clone, and run this code locally strictly for personal, educational, or client/hiring evaluation purposes.

#### **Prohibited Use**
You may not copy, modify, redistribute, sublicense, publish, or deploy any part of this codebase in any production, commercial, or public project without prior written permission from Bokken LLC.

#### **Third-Party Software**
Any third-party open-source packages, models, or binaries referenced or bundled in these Dockerfiles remain the property of their respective owners and are governed by their original open-source licenses.

### **Disclaimer of Warranty & Limitation of Liability**

THIS SOFTWARE AND DOCUMENTATION ARE PROVIDED "AS IS," WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NONINFRINGEMENT. IN NO EVENT SHALL BOKKEN LLC OR ITS MEMBERS BE LIABLE FOR ANY CLAIM, DAMAGES, OR OTHER LIABILITY—WHETHER IN AN ACTION OF CONTRACT, TORT, OR OTHERWISE—ARISING FROM, OUT OF, OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

For commercial licensing inquiries or permission requests, please contact **jash@stny.rr.com**.
