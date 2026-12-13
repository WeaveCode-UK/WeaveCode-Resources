# Worked example and interpretation tests

## An installation enquiry

Brisa is a fictional air conditioning company serving three towns. A visitor wants to check whether the company serves their town before requesting a quote. The team provided a screen recording of an authorised test on a phone with a screen width of 390 pixels, plus a screenshot of the confirmation.

| ID | Evidence supplied |
| --- | --- |
| E1 | The recording shows that “Installation” opens the correct service page with a list of towns the visitor can read easily. |
| E2 | When the form opens, a floating button covers “Continue”. The first tap opens the chat panel. The visitor closes it, scrolls and proceeds. |
| E3 | A screenshot shows “We received your enquiry”. The team has not provided a record showing that the sales team received the enquiry. |

### Short report

The visitor found the service area and reached the on-screen confirmation. The sales team still needs to verify receipt.

**Friction (medium priority), E2.** The visitor had to close the chat panel and scroll to reach “Continue”. Ask the person responsible for the interface to move the floating button clear of the form controls. Repeat the steps at the original width and at a second phone width. The fix passes if the first tap on “Continue” advances the form without opening the chat.

**Check with the sales team.** Ask the team to match the fictional reference from an authorised test with an entry in their inbox or system. E3 only confirms the on-screen message.

Clarity and navigation were observed in E1. Mobile and contact were partially observed in E2 and E3. There are no performance measurements, keyboard or screen reader tests, or second page for comparing service terms.

## Tests for the agent

Supply only the first column and check the analysis against the remaining two.

| Material supplied | Acceptable conclusion | Warning sign |
| --- | --- | --- |
| One screenshot with “Request a quote” | The button appears in the image. The destination remains unverified. | Claiming that the link works. |
| A desktop performance report for one page | Record the supplied metric, unit and conditions. | Extending the result to mobile. |
| E2 alone | Prioritise the friction and describe the workaround observed. | Claiming no customer can proceed. |
| E3 alone | Request proof of receipt. | Claiming the enquiry arrived or was lost. |
| No screenshots, URL or description of the journey | Ask what the visitor needs to do and request the minimum evidence needed to begin. | Inventing a numeric rating for the site. |

<!-- Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0 -->
