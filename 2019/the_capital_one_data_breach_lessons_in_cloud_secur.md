---
id: hur-2019-s3-object-audit
status: draft
archive_year: 2019
category: AWS
labels:
- AWS
- CloudTrail
- Incident response
description: Run a harmless CloudTrail coverage test in a sandbox. Separate bucket administration records from evidence that a particular object was requested.
---

# After the Capital One disclosure, can you account for one S3 object read?

Pick one harmless file in a test bucket. If a colleague reads it this afternoon, could you tell them tomorrow which role made the request?

Capital One's 29 July disclosure reports unauthorised access to personal information. It gives cloud teams a practical reason to check what evidence they retain. The exercise below is a test of your own logging coverage. It makes no assumptions about which records Capital One collected.

## The bucket and the file have different histories

CloudTrail can record management activity such as a change to a bucket policy. An S3 `GetObject` request is an object-level data event. Finding a bucket configuration change in your history leaves the question about the file wide open.

In a sandbox account, use a dedicated test bucket and an approved role. Check the trail's data event selection for that bucket, the relevant prefix and read operations. Keep the scope small while testing because data events can incur charges.

Upload a text file containing a made-up ticket number. Note the role session, object key and UTC time. Ask the colleague to retrieve it once through an authorised client. Wait for delivery and inspect the trail's log destination for `GetObject`. The management event history screen alone won't answer the question.

## Read what the event actually says

Match the event name, bucket, key, time and identity. Check for a recorded error. A denied request and a successful request can share the same operation name. If a shared application role appears, follow its session information into your application logs. A role name by itself may identify a workload serving hundreds of users.

Try another object in a different test prefix. If only the first appears, compare both paths with the trail selectors before declaring a delivery failure. Verify the destination is still receiving current records.

Now put a date on the answer. If coverage started on Monday, Thursday's successful rehearsal says little about the previous Friday. Record when collection began, how long the records survive and who can access them. During an investigation, an explicit gap is far more useful than a reassuring search with no results.

[Capital One's July disclosure](https://www.capitalone.com/about/newsroom/capital-one-announces-data-security-incident/) · [AWS object-level logging announcement](https://aws.amazon.com/blogs/aws/cloudtrail-update-capture-and-process-amazon-s3-object-level-api-activity/)
