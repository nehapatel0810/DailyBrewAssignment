# AI_NOTES.md – My Development Notes

During this assignment, I used ChatGPT as a coding assistant to help me understand requirements, explore solutions, debug issues, and improve my implementation.

I learned that AI suggestions are useful starting points, but they should always be checked against the actual project. These are three situations where I had to investigate the output and make corrections myself.

## 1. Three Issues I Identified and Addressed

### Issue 1: Product Images – Fixed CSS Was Affecting the Layout

**What happened:**  
While developing the product showcase, the product images were not displaying as expected. There was unwanted space around the images, and some parts were getting cropped on mobile screens.

**How I identified it:**  
I tested different CSS changes and noticed that the issue was not with the original image files. The image container's fixed height and styling were affecting how the images appeared.

**What I changed:**  
I removed the unnecessary fixed-height styling and used automatic image height with `object-fit: contain`.

**What I learned:**  
A responsive image should preserve its original proportions instead of being forced into a fixed-size container.

### Issue 2: Promotional Offer – Date Validation Needed Testing

**What happened:**  
The offer banner was supposed to appear only between the dates configured in `offer.json`. During testing, the banner did not behave as expected when I changed the dates.

**How I identified it:**  
Instead of checking only the active offer, I deliberately changed the dates to a future period to test the inactive condition.

**What I changed:**  
I reviewed the JavaScript date comparison and corrected the logic to check whether the current date falls between the configured start and end dates.

**What I learned:**  
Testing both positive and negative conditions is important. A feature is not fully tested just because it works in one situation.

### Issue 3: Chatbot Retrieval – Relevant Context Was Not Always Retrieved

**What happened:**  
During Brew Buddy testing, a question about product ingredients did not retrieve the expected knowledge-base information.

**How I identified it:**  
I checked the chatbot's output and investigated the keyword-based retrieval approach. I understood that the retrieval logic depends on matching question keywords with the content in the knowledge base.

**What I changed:**  
I reviewed the retrieval logic and tested the chatbot again to investigate how relevant entries were selected.

**What I learned:**  
A smaller prompt does not automatically mean a better chatbot. The important part is reducing unnecessary context without losing the information needed to answer the question.

---

## 2. One Technical Decision I Made Independently

### Choosing Image Quality Over Uniform Fixed Dimensions

During the product page development, I had to decide how to display two product images consistently.

Using fixed image dimensions could make the layout look uniform, but it also caused cropping on smaller screens. I decided to preserve the original image proportions instead of forcing both images into identical dimensions.

I chose this because displaying the complete product image was more important for a product showcase than maintaining exactly equal image heights.

This decision helped me achieve a cleaner layout while keeping the images fully visible on mobile devices.

---

## 3. My Main Takeaway

This assignment taught me that using an AI coding assistant is not just about asking it to generate code. It is also about giving clear instructions, checking its suggestions, identifying incorrect results, and deciding which solution is actually suitable for the project.

I found that testing the implementation and understanding why something was not working were just as important as writing the code itself.