---
title: 'Codex Student Credits: SheerID Errors Explained'
description: Stuck at SheerID for Codex student credits? OpenAI's terms split Verification Limit Exceeded, a wrong account and missing credits, plus adding a school.
date: 2026-12-11
lastmod: 2026-12-11
verified: '2026-12-11'
category: ai
tags:
- AI tools
cover:
  image: '/images/covers/cloud-ai.jpg'
  alt: 'A laptop showing lines of code on a wooden desk'
  hidden: false
answer: SheerID verifies your name, school and date of birth rather than your email, so a second attempt from another account with the same details hits "Verification Limit Exceeded" and the fix is to sign back in to the original account; OpenAI cannot reset SheerID or move the eligibility, so only the verified account can claim. If you are verified and still see no credits, check the Codex usage page in the personal workspace before contacting support, and use "Don't see your school? Request to have it added" when the school is missing. Checked 11 December 2026.
read_note: OpenAI Help Center articles Codex credits for Students (20001147) and the ChatGPT Back to School offer (20001493) in English and Chinese, the public claim page chatgpt.com/codex/students, and SheerID's Add School Request article and FAQ, all read on 11 December 2026; anything not stated is marked unverified.
related:
- chatgpt-subscription-api-credits
- github-student-pack-rejected
aliases:
- /en/guides/codex-students-sheerid-verification/
- /guides/codex-students-sheerid-verification/
---

Codex student credits go through SheerID, and the failures come in only a few shapes: the claim keeps sending you back to verification, a "Verification Limit Exceeded" message, credits tied to the wrong account, or no 2,500 credits on the usage page after verifying. This guide separates them using OpenAI's own terms.

## The short answer: identify the case first

- **Sent back to verification, or Verification Limit Exceeded**: SheerID checks your name, school and date of birth, not your email; verifying again from another account with the same details hits the limit. Sign in to the original account. See Case 1.
- **Claimed on the wrong account**: OpenAI cannot reset SheerID or move the eligibility, so the verified account is the only one that can claim. See Case 2.
- **Verified but no credits**: Check you are signed in to the same ChatGPT account, then look at the Codex usage page in the personal workspace; if it is still missing, contact OpenAI Support. See Case 3.
- **School not found**: Search the full name in SheerID's school field and use "Don't see your school? Request to have it added". See the school section.

{{< ad >}}

## Case 1: Verification Limit Exceeded

OpenAI files this under "already verified, but the claim keeps returning you to the verification page": usually you are signed in to a different account than the one you verified with. SheerID's verification is tied to your personal information, name, school and date of birth, not your email, so entering the same details from another account can trigger "Verification Limit Exceeded".

- **Find the original account**: Sign in to the ChatGPT account you used to complete verification, then return to the student offer page.
- **Stop re-verifying**: Repeating the same details from another account only hits the limit again; OpenAI says it cannot reset verification and mentions no waiting period.
- **If the original account is unreachable**: Ask Support; a fresh account with a second verification is not a workaround.

## Case 2: the wrong account cannot be transferred

In OpenAI's words, it cannot reset the SheerID verification process or transfer eligibility to another account. If you verified but used the wrong email or account, you have to keep using the verified account to claim the credits.

- **One per student**: OpenAI limits the offer to one credit offer per student, and it cannot be shared, transferred or sold.
- **A different email is fine**: Your ChatGPT sign-in email need not be your university email; only the SheerID step needs the university address.
- **Paid subscribers qualify too**: An existing ChatGPT subscription does not block the credits; they are applied to the same account.

## Case 3: verified, but no credits on the usage page

OpenAI's steps are: confirm the account, return to the offer page, then check the Codex usage page in the personal workspace.

1. Sign in to the ChatGPT account that completed SheerID verification.
2. Return to the Codex student offer page, signed in.
3. Open the Codex usage page and confirm 2,500 credits, the equivalent of $100, are showing.
4. If the balance is still missing or the page keeps asking you to verify, contact OpenAI Support with the last step you completed and your verification reference.

- **Where to look**: OpenAI's help page says to check the personal workspace of the ChatGPT account you claimed with.
- **Running out**: OpenAI says you can buy more credits to extend Codex usage once the balance is gone.

{{< ad >}}

## When SheerID cannot find your school

OpenAI publishes no list of eligible schools and lists "a school or program outside the eligible school types for this offer" among the common eligibility errors, saying only that eligibility is subject to successful verification. For a different student offer (ChatGPT Plus Back to School, closed 31 October 2026), OpenAI's help page states that SheerID determines whether your institution and enrollment are eligible and sends school-listing and document questions to SheerID's support form; the Codex offer likely works the same way (inferred).

1. Go through a real claim once and enter your university email so SheerID can check your enrollment; OpenAI's Back to School help page says SheerID may check school records, use your school's single sign-on, or ask for documents.
2. If the school does not appear, click "Don't see your school? Request to have it added" and give the full name and website.
3. Submitting does not guarantee the school is added: SheerID researches each request and adds only qualifying schools to this programme's school dropdown, emailing you if it is added; SheerID's Add School Request FAQ says this can take up to 30 days.
4. A school SheerID already rates ineligible, such as a high school for a university offer, does not appear in the dropdown; the request form shows it as ineligible rather than adding it.

- **Only covered countries count**: The Codex offer covers the US and Canada only, so a school elsewhere cannot be added to it.
- **Near-identical names count**: If a school with a slightly different name looks like yours, copy the name SheerID lists and paste it back into the verification form.

## FAQ

- **Must I sign in with my university email?**: No. The ChatGPT sign-in email can differ from the university email, which is only needed for SheerID.
- **Does the free plan qualify?**: Yes. Free, Go, Plus and Pro all work, and the credits are applied to that account after verification.
- **Is this API credit?**: No. OpenAI calls these ChatGPT credits that extend Codex usage beyond your plan's limits, and an API key alone is not eligible.
- **How long do the credits last?**: 12 months after the grant date, and anything unused after that stops working.
- **Is the four-month Plus offer still open?**: The public offer closed on 31 October 2026; students SheerID verified by then can still finish claiming with the same account.
- **Can I pass the credits to a classmate?**: No. They cannot be shared, transferred or sold.

## Caveats and open questions

- **The exact limit**: OpenAI only says the "Verification Limit Exceeded" message can appear; it gives no number of attempts and no reset period (unverified).
- **Waiting after a failure**: no cooling-off period is stated, and OpenAI says it cannot reset the SheerID process.
- **Timing of an add-school request**: SheerID says research can take up to 30 days, with no guarantee the school is added.
- **Paid "verification help"**: verification is tied to your name, school and date of birth, so a third party cannot legitimately verify for you.

## Sources

- [Codex credits for Students - Terms of Service](https://help.openai.com/en/articles/20001147): eligibility, SheerID verification, the wrong-account and Verification Limit Exceeded sections, and the API-credit answer.
- [Codex credits for Students - Chinese edition](https://help.openai.com/zh-hans-cn/articles/20001147): the Chinese wording for credits covering Codex usage beyond your plan's limits, and the personal workspace.
- [Codex for university students](https://chatgpt.com/codex/students): the public claim page, including the personal workspace and the 2,500 credits.
- [ChatGPT Back to School offer for students](https://help.openai.com/en/articles/20001493): how SheerID decides eligibility, the SheerID support form for school listings and document review, and the 31 October 2026 close.
- [How to submit an Add School Request form](https://sheerid.zendesk.com/hc/en-us/articles/17059144130459-How-to-submit-an-Add-School-Request-form): the request link on the school dropdown, individual research, and the email if the school is added.
- [Add School Request FAQ](https://verify.sheerid.com/add-school-request-faq/): a country missing from the dropdown means ineligible, requests are never guaranteed, and research can take up to 30 days.

