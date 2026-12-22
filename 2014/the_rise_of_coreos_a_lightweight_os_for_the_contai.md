---
id: hur-2014-coreos-reboot
status: draft
archive_year: 2014
category: CoreOS
labels:
- CoreOS
- Containers
- Availability
description: Calculate what three container hosts can carry while one restarts. See why a successful boot can still leave a queue growing.
---

# Can your service afford a CoreOS reboot?

Three machines serve a college results website. Every machine is working. The CPU graphs look comfortable. Is it safe to restart one of them just as students start checking their marks?

Give me the rate at which **two** machines can finish requests and I'll have a much better answer. The attractive part of CoreOS is how little work it takes to replace the operating system underneath your containers. Your students will judge the update by what happens to the results page.

## What changes on disk

CoreOS keeps two root partitions. While the system runs from one, the updater can write a new operating system image to the other. A reboot brings the new copy into use. Downloading the update and putting it to work are separate events.

That arrangement saves you from changing a running collection of system packages one at a time. It also puts a very definite break in the life of every process on that machine. A container packages the application and its dependencies. It still shares the host kernel. While that kernel is starting up, the container can't answer an HTTP request.

## Count completed pages

Suppose a rehearsal with representative requests gives the following figures. These are invented numbers for planning. Assume each host can complete 40 requests per second at the response time the college accepts, and the database has capacity to spare.

| State | Available capacity per second | Arrivals per second |
|---|---|---|
| All three serving | 120 | 90 |
| One restarting | 80 | 90 |
| All three back | 120 | 90 |

For every second in the middle row, ten requests have to wait or fail. Give the machine a minute away and you have up to 600 waiting requests if the queue holds them all. With the third host back, 30 places per second are available to clear that queue. The arithmetic says another 20 seconds.

That's a generous estimate. A browser can give up and the student can press Refresh. Your neat queue now contains extra work, some of it for people who've already left.

At midnight, suppose the same site gets 50 requests a second. Two hosts have 30 places to spare. Exactly the same update now has quite a different risk.

## A restarted machine owes you a page

CoreOS offers locksmith to coordinate reboots across a cluster. Limiting simultaneous restarts helps, but it can't tell you whether the college's application can look up a result.

During a rehearsal, take one host out of the serving pool and watch the remaining pair. Use a test student with a known result. Fetch that result through the normal site, record the response time and watch for errors. If the test slows sharply even below 80 requests a second, investigate the shared database and the spread of work across hosts before relying on the table.

Once the first machine returns, try the same test against it through your maintenance setup. A static welcome page can work while the results service is still waiting for a database connection. Wait for a correct answer and a falling queue before moving on to another machine.

For the college, I'd schedule the rehearsal well before results day. It's a particularly bad day to find out how much traffic two hosts can handle.

[How the first stable CoreOS release updates a host](https://www.infoq.com/news/2014/08/coreos-first-stable-release/) · [CoreOS reboot coordination](https://github.com/coreos/locksmith)
