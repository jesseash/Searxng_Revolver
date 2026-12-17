# **SearXNG Gatling Gun**

## **Requirements**

* **OS:** WSL2 or Linux
* **Container Runtime:** Docker (with Docker Compose)
* **Testing:** Python 3 (to run the test harness)

---

## **Description**

The **SearXNG Gatling Gun** was designed to solve the problem of hitting rate limits during heavy LLM prompt testing. The SearXNG engine runs on top of other search engines—in this instance, **Google**, **DuckDuckGo**, **Yahoo**, and **Bing** (with search API keys, it can run on many more). By default, SearXNG queries all configured search engines in parallel, which won’t do much good if your LLM prompt testing exhausts all four rate limits at once.

The core idea here is similar to what Richard Gatling had in mind—only the culprit in this case isn't a single barrel overheating from rapid fire, but search endpoints hitting rate limits. The redistribution of resources to save time and money is an age-old problem, and how it is solved depends on the business and strategy required. This repository is meant purely as a **proof-of-concept demonstration** and serves as a single component in a larger architecture combining LLMs and MCP servers for web scraping.

#### **Key Benefits & Architecture**
* **Rate-Limit Reduction:** Rotating through 4 different search engines one at a time cuts your per-engine rate limit load to 1/4th.
* **API Cost Optimization:** If you already have search API keys, you can integrate engines without keys to stretch free tiers and significantly reduce overall API usage rates.
* **Proxy & Failover Routing:** The SearXNG Gatling Gun is built into the official SearXNG Docker image (`docker.io/searxng/searxng:latest`). It starts up as a proxy server before passing control over to SearXNG. It listens on port **`8081`** and programmatically routes query calls to SearXNG on port **`8080`** using a single search engine criterion per request.

> **Source Code Availability:** The source code for SearXNG Gatling Gun resides in a private repository where it can be viewed by Bokken LLC employees, collaborators, and prospective clients. The Docker image contains the compiled binary version of that same source code.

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
python3 test_searxng_gatling_gun.py
```
#### **Expected Output**
```text
jesse@Jesse4:~/SearxngGatlingGun\$ python3 test_searxng_gatling_gun.py
Testing gatling gun at http://localhost:8081/search with 5 queries...

================================================================================
[1/5] PASS | Query: 'linux kernel architecture'
      Engine(s): ['google cse'] | Total Hits: 20 | Time: 0.53s
--------------------------------------------------------------------------------
   1. Introduction — The Linux Kernel documentation
      https://github.io
   2. Linux Kernel Architecture Overview | by Majidbasharat - Medium
      https://medium.com
   3. Anatomy of the Linux kernel - IBM Developer
      https://ibm.com
   ... (17 more hits)

================================================================================
[2/5] PASS | Query: 'python asyncio event loop'
      Engine(s): ['bing'] | Total Hits: 10 | Time: 0.28s
--------------------------------------------------------------------------------
   1. Welcome to Python.org
      https://python.org
   2. Download Python | Python.org
      https://python.org
   3. Python 3.15 documentation
      https://python.org
   ... (7 more hits)

================================================================================
[3/5] PASS | Query: 'kubernetes k3s networking'
      Engine(s): ['yahoo'] | Total Hits: 7 | Time: 0.76s
--------------------------------------------------------------------------------
   1. Networking - K3s
      https://k3s.io
   2. Cluster Networking | Kubernetes
      https://kubernetes.io
   3. Network Policies | Kubernetes
      https://kubernetes.io
   ... (4 more hits)

================================================================================
[4/5] PASS | Query: 'docker multi stage build'
      Engine(s): ['google cse'] | Total Hits: 20 | Time: 0.30s
--------------------------------------------------------------------------------
   1. Multi-stage builds - Docker Docs
      https://docker.com
   2. Shrink your image with multi-stage builds | Docker Learn
      https://docker.com
   3. Understanding Multi-Stage Docker Builds - Blacksmith
      https://blacksmith.sh
   ... (17 more hits)

================================================================================
[5/5] PASS | Query: 'rust memory safety'
      Engine(s): ['bing'] | Total Hits: 10 | Time: 0.17s
--------------------------------------------------------------------------------
   1. Rust Programming Language
      https://rust-lang.org
   2. Install Rust - Rust Programming Language
      https://rust-lang.org
   3. Rust Documentation
      https://rust-lang.org
   ... (7 more hits)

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

For commercial licensing inquiries or permission requests, please contact **jash@https://rr.com**.
