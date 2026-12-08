*This project has been created as part of the 42 curriculum by slidriss.*

# NetPractice

## Description

NetPractice is a practical networking project from the 42 curriculum designed to introduce the fundamentals of computer networks. The objective is to understand how devices communicate by configuring simulated networks using IPv4 addressing, subnet masks, default gateways, routers, and switches.

The project consists of **10 independent levels**. For each level, the network must be correctly configured so that all communication requirements are satisfied. Once a level is completed, its configuration must be exported for submission.

---

# Instructions

## Running the training interface

1. Download the NetPractice archive from the project page.
2. Extract the archive.
3. Open a terminal in the extracted directory.
4. Start the training interface by running:

```bash
./run.sh
```

If `run.sh` does not work, launch a local HTTP server manually:

```bash
python3 -m http.server 49242
```

Then open your web browser and go to:

```text
http://localhost:49242
```

## Completing the exercises

* Enter your **42 login** (`slidriss`) to load your personal configuration.
* Complete each of the **10 levels** by modifying only the editable fields.
* Use **Check again** to validate your solution.
* When a level is successfully completed, click **Get my config** to export the configuration file.
* Repeat this process until all 10 levels have been completed.

## Submission

The repository must contain:

* `README.md`
* The **10 exported configuration files**, **one for each level**, placed at the **root of the repository**.

No additional installation or compilation steps are required.

---

# Resources

## Documentation

* RFC 791 – Internet Protocol (IPv4)
* RFC 950 – Internet Standard Subnetting Procedure
* Cisco Networking Academy – Introduction to Networks
* MDN Web Docs – Networking Basics

## Networking concepts studied

* TCP/IP addressing
* IPv4 addresses
* Subnet masks
* Network and host identification
* Default gateways
* Routers
* Switches
* Network routing
* Local Area Networks (LAN)
* OSI model (with emphasis on the Network and Data Link layers)

## AI usage

Artificial intelligence was used only as a learning aid to better understand networking concepts, review English wording, and clarify theoretical explanations. All network configurations, troubleshooting, and exported solutions were completed manually and verified using the official NetPractice interface.
