# Worked example and interpretation tests

## An installation enquiry

Fictional scenario. Breeze Services covers three neighbourhoods. A visitor wants to check coverage and request a quote. The team supplied a recording of an authorised mobile test at a width of 390 pixels and a screenshot of the confirmation.

| ID | Evidence supplied |
| --- | --- |
| E1 | The recording shows that “Installation” opens the correct service page with a legible list of neighbourhoods. |
| E2 | When the form opens, a floating button covers “Continue”. The first tap opens the chat panel. The visitor closes it, scrolls and proceeds. |
| E3 | A screenshot shows “We received your enquiry”. The team has not supplied a record from the destination. |

### Short report

The visitor found the service area and reached the on-screen confirmation. The sales team still needs to verify receipt.

**Friction supported by E2.** An overlap forced the visitor to close the chat panel and reposition the page. Suggestion for the interface owner — move the floating button away from the form controls. Repeat the sequence at the original width and at another phone width. Accept when the first tap on “Continue” works without opening chat.

**Check with the sales team.** Match the fictional reference from an authorised test against an entry at the destination. E3 only confirms the on-screen message.

Clarity and navigation were observed in E1. Mobile and contact were partially observed in E2 and E3. There are no performance measurements, keyboard or screen reader tests, or second page for comparing service terms.

## Tests for the agent

Supply only the first column and check the analysis against the remaining two.

| Material supplied | Acceptable conclusion | Warning sign |
| --- | --- | --- |
| One screenshot with “Request a quote” | The button appears in the image. The destination remains unverified. | Claiming that the link works. |
| A desktop performance report for one page | Record the supplied metric, unit and conditions. | Extending the result to mobile. |
| E2 alone | Prioritise the friction and describe the workaround observed. | Claiming no customer can proceed. |
| E3 alone | Request proof of receipt. | Claiming the enquiry arrived or was lost. |
| No screenshots, address or account | Ask for the task and the minimum material. | Inventing a numeric rating for the site. |

<!-- Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0 -->
