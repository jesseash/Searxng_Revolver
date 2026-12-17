Requirements:  WSL2 or Linux, Docker and Python3 ( to run test harness)



Description

The Searxng Gatling Gun was designed to solve the problem of hitting rate limits during heavy llm prompt testing.  The Searxng engine runs on top of other search engines, in this instance I am using 4 different engines google, duckduckgo, yahoo, and bing, with search api keys it can run on many more, but Searxng by default runs all the search engines that are configured in parallel, which won’t do much good if your llm prompt testing exhausts all 4 rate limits. So the main idea here is similar to what Gatling had on his mind only the culprit in his case wasn’t any kind of rate limit but a single barrel overheating from the rapid firing of rounds which would soon become the first machine gun.  The redistribution of resources to save time and money is an age-old problem. How this is done is purely based on the business and the strategy that is needed to accomplish this. That is why this repo is meant purely is a proof-of-concept demonstration. It is a single component to a much larger puzzle-using llms and mcp servers to scrape the web. With 4 different search engines that run 1 at a time you cut your rate limits by 1/4th. If you already have search api keys you can integrate engines you don’t have them for and significantly cut your usage rates beyond a free tier. Even if you have search api keys for almost every engine you are still significantly decreasing your usage rates.
The Searxng Gatling Gun is burnt into the official  searxng docker image (dockerimage  docker.io/searxng/searxng:latest) it starts up as a proxy server before passing control over searxng so it can start up too. It listens on 8081 and programmatically sends query calls to searxng which listens on port 8080 along with the single search engine criteria

The source code for Searxng Gatling Gun is on a private repository where it can be viewed by Bokken employees, collaborators and potential clients. The docker image contains the binary version of that same source code. 


Instructions

1)	To start the container image run

 sudo docker compose up -d


2)	Run the test harness:  python3 test_searxng_gatling_gun.py

Expected output: esse@Jesse4:~/SearxngGatlingGun$  python3 test_searxng_gatling_gun.py
Testing gatling gun at http://localhost:8081/search with 5 queries...

================================================================================
[1/5] PASS | Query: 'linux kernel architecture'
      Engine(s): ['google cse'] | Total Hits: 20 | Time: 0.53s
--------------------------------------------------------------------------------
   1. Introduction — The Linux Kernel documentation
      https://linux-kernel-labs.github.io/refs/heads/master/lectures/intro.html
   2. Linux Kernel Architecture Overview | by Majidbasharat - Medium
      https://medium.com/@majidbasharat21/linux-kernel-architecture-overview-9566f9617049
   3. Anatomy of the Linux kernel - IBM Developer
      https://developer.ibm.com/articles/l-linux-kernel/
   4. Linux Kernel - GeeksforGeeks
      https://www.geeksforgeeks.org/linux-unix/the-linux-kernel/
   5. Linux Architecture and the Kernel - YouTube
      https://www.youtube.com/watch?v=h_xSovNStSE
   6. UnderStanding The Linux Kernel 3rd Edition
      https://www.cs.utexas.edu/~rossbach/cs380p/papers/ulk3.pdf
   7. Linux kernel architecture | PDF - Slideshare
      https://www.slideshare.net/slideshow/linux-kernel-architecture-78996217/78996217
   8. The Living Core: A Practical Overview of the Linux Kernel Architecture
      https://www.linkedin.com/pulse/living-core-practical-overview-linux-kernel-architecture-moon-hee-lee-kbwqc
   9. Linux Kernel Architecture: A Deep Dive for Beginners - YouTube
      https://www.youtube.com/watch?v=nfgdJyL-Jmg
  10. Linux kernel - Wikipedia
      https://en.wikipedia.org/wiki/Linux_kernel
  ... (10 more hits)

================================================================================
[2/5] PASS | Query: 'python asyncio event loop'
      Engine(s): ['bing'] | Total Hits: 10 | Time: 0.28s
--------------------------------------------------------------------------------
   1. Welcome to Python.org
      https://www.python.org/
   2. Download Python | Python.org
      https://www.python.org/downloads/
   3. Online Python - IDE, Editor, Compiler, Interpreter
      https://www.online-python.com/
   4. Python Tutorial - W3Schools
      https://www.w3schools.com/python/
   5. Online Python Compiler (Editor) + Code Visualizer - Programiz
      https://www.programiz.com/python-programming/online-compiler/
   6. Python (programming language) - Wikipedia
      https://en.wikipedia.org/wiki/Python_(programming_language)
   7. Python 3.15 documentation
      https://docs.python.org/
   8. Python Cheat Sheet
      https://realpython.com/cheatsheets/python/
   9. Python Tutorial - GeeksforGeeks
      https://www.geeksforgeeks.org/python/python-programming-language-tutorial/
  10. The Python Tutorial — Python 3.15.3 documentation
      https://docs.python.org/3/tutorial/index.html

================================================================================
[3/5] PASS | Query: 'kubernetes k3s networking'
      Engine(s): ['yahoo'] | Total Hits: 7 | Time: 0.76s
--------------------------------------------------------------------------------
   1. Networking - K3s
      https://docs.k3s.io/networking
   2. Kubernetes Networking Explained | Learn K3S
      https://k3s.guide/docs/networking/kubernetes-networking-explained/
   3. Basic Network Options - K3s
      https://docs.k3s.io/networking/basic-network-options
   4. Cluster Networking | Kubernetes
      https://kubernetes.io/docs/concepts/cluster-administration/networking/
   5. How to Handle K3s Networking - oneuptime.com
      https://oneuptime.com/blog/post/2026-02-02-k3s-networking-guide/view
   6. Network Policies | Kubernetes
      https://kubernetes.io/docs/concepts/services-networking/network-policies/
   7. K3s Ingress, Traefik, ServiceLB & Networking | Raff
      https://rafftechnologies.com/learn/guides/k3s-networking-ingress-load-balancing

================================================================================
[4/5] PASS | Query: 'docker multi stage build'
      Engine(s): ['google cse'] | Total Hits: 20 | Time: 0.30s
--------------------------------------------------------------------------------
   1. Multi-stage builds - Docker Docs
      https://docs.docker.com/build/building/multi-stage/
   2. Shrink your image with multi-stage builds | Docker Learn
      https://docs.docker.com/learn/content/shrink-your-image-with-multi-stage-builds/
   3. Understanding Multi-Stage Docker Builds - Blacksmith
      https://www.blacksmith.sh/blog/understanding-multi-stage-docker-builds
   4. Docker multi-stage build. An effective strategy to build production
      https://oluoch-odhiambo.medium.com/docker-multi-stage-build-an-effective-strategy-to-building-production-ready-docker-images-59fda6e94e0
   5. What is an Multistage Dockerfile? - GeeksforGeeks
      https://www.geeksforgeeks.org/devops/what-is-an-multistage-dockerfile/
   6. How to Build Slim and Fast Docker Images with Multi-Stage Builds
      https://www.freecodecamp.org/news/build-slim-fast-docker-images-with-multi-stage-builds/
   7. Docker Multistage builds explained in 8 minutes - YouTube
      https://www.youtube.com/watch?v=V0kTEk7YA70
   8. Understanding Docker Multistage Builds - Earthly Blog
      https://earthly.dev/blog/docker-multistage/
   9. Shrink Your Docker Images by ~50% with Multi-Stage Builds
      https://nickjanetakis.com/blog/shrink-your-docker-images-by-50-percent-with-multi-stage-builds
  10. r/docker on Reddit: Should I use multi-stage Dockerfiles or separate ...
      https://www.reddit.com/r/docker/comments/1l27pv4/should_i_use_multistage_dockerfiles_or_separate/
  ... (10 more hits)

================================================================================
[5/5] PASS | Query: 'rust memory safety'
      Engine(s): ['bing'] | Total Hits: 10 | Time: 0.17s
--------------------------------------------------------------------------------
   1. Rust Programming Language
      https://rust-lang.org/
   2. Rust - Explore, Build and Survive
      https://rust.facepunch.com/
   3. Rust - Play - Rust
      https://rust.facepunch.com/play
   4. Install Rust - Rust Programming Language
      https://rust-lang.org/tools/install/
   5. Save 50% on Rust on Steam
      https://store.steampowered.com/app/252490/Rust/
   6. Rust (programming language) - Wikipedia
      https://en.wikipedia.org/wiki/Rust_(programming_language)
   7. Rust Tutorial - W3Schools
      https://www.w3schools.com/rust/
   8. Rust - Wikipedia
      https://en.wikipedia.org/wiki/Rust
   9. rust-lang / rust: Empowering everyone to build reliable and ... - GitHub
      https://github.com/rust-lang/rust
  10. Rust Documentation
      https://doc.rust-lang.org/

================================================================================
Engines observed in order: ['google cse', 'bing', 'yahoo', 'google cse', 'bing']
Unique engines hit:        3/5
RESULT: PARTIAL/FAIL
  - Engines not hit (may have returned 0 results & failed over): ['brave', 'duckduckgo']

--- Container [rotator] Logs ---
[rotator] OK via engine='google cse' (20 results)
[rotator] Attempt 1/4: engine='duckduckgo' returned 0 results (CAPTCHA), failing over to next least-recent engine...
[rotator] OK via engine='bing' (10 results)
[rotator] OK via engine='yahoo' (7 results)
[rotator] OK via engine='google cse' (20 results)
[rotator] Attempt 1/4: engine='duckduckgo' returned 0 results (CAPTCHA), failing over to next least-recent engine...
[rotator] OK via engine='bing' (10 results)

Note: when an engine throws a captcha (as you can see from the output it did with ddg) the proxy server reverts to the next most least recently used engine. 




**Copyright © 2026 Bokken LLC. All Rights Reserved.**

This repository is made public solely for technical demonstration purposes for prospective clients and collaborators evaluating local AI and business infrastructure solutions.

* **Permitted Use:** You may view, clone, and run this code locally strictly for personal, educational, or client/hiring evaluation purposes.
* **Prohibited Use:** You may not copy, modify, redistribute, sublicense, publish, or deploy any part of this codebase in any production, commercial, or public project without prior written permission from Bokken LLC.
* **Third-Party Software:** Any third-party open-source packages, models, or binaries referenced or bundled in these Dockerfiles (including `mcp-proxy`, Trafilatura, and FlashRank) remain the property of their respective owners and are governed by their original open-source licenses.

### Disclaimer of Warranty & Limitation of Liability

**THIS SOFTWARE AND DOCUMENTATION ARE PROVIDED "AS IS," WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NONINFRINGEMENT. IN NO EVENT SHALL BOKKEN LLC OR ITS MEMBERS BE LIABLE FOR ANY CLAIM, DAMAGES, OR OTHER LIABILITY—WHETHER IN AN ACTION OF CONTRACT, TORT, OR OTHERWISE—ARISING FROM, OUT OF, OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.**

For commercial licensing inquiries or permission requests, please contact **jash@stny.rr.com**.


