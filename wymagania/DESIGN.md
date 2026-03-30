# Design System Specification

## 1. Overview & Creative North Star: "The Academic Editorial"

This design system is built to bridge the gap between institutional authority and modern digital fluency. We are moving away from the "SaaS-template" look in favor of a **High-End Editorial** experience. 

**The Creative North Star: The Academic Editorial.** 
This concept treats the digital interface like a premium, bespoke publication. It uses aggressive whitespace (breathing room), intentional asymmetry, and deep tonal shifts to guide the user. We reject the "flat" web by using layered surfaces that mimic physical cardstock and glass, creating a sense of sophisticated depth and trust.

**Visual Pillars:**
*   **Intentional Asymmetry:** Breaking the grid to draw attention to key narratives.
*   **Tonal Depth:** Replacing harsh borders with soft background transitions.
*   **Atmospheric Contrast:** High-impact dark-themed sections (Inverted Surfaces) juxtaposed against airy, light-grey landscapes.

---

## 2. Colors

Our palette is anchored in a sophisticated "Warm Industrial" spectrum, punctuated by a surgical use of "Heritage Red."

### Surface Hierarchy & Nesting
To achieve an editorial feel, we prohibit the use of 1px solid borders for sectioning (**The No-Line Rule**). Hierarchy is defined strictly through color shifts and "The Layering Principle."

*   **Foundation:** Use `surface` (#f9f9f9) as the canvas for the page.
*   **Nesting:** Place a `surface-container-low` (#f3f3f3) block to define a section. Inside that, use `surface-container-lowest` (#ffffff) for card-based content to create a natural, "lifted" feel.
*   **Heroic Inversion:** For impact sections (like the "How it Works" section in the mockup), use `inverse-surface` (#2f3131).

### Glass & Texture
*   **Glassmorphism:** For floating navigation or modal overlays, use a semi-transparent `surface` color with a `backdrop-filter: blur(20px)`.
*   **Signature Textures:** Use a subtle radial gradient on primary CTAs transitioning from `primary` (#920007) to `primary_container` (#bf000c). This prevents the "flat" button look and adds a premium sheen.

---

## 3. Typography

The typographic system creates an authoritative voice through high-contrast scales.

*   **Headlines (Epilogue):** This is our "Editorial Voice." `display-lg` and `headline-lg` should be used with tight letter-spacing to feel impactful and grounded. It conveys prestige and tradition.
*   **Body (Manrope):** Chosen for its high x-height and modern legibility. `body-lg` is the workhorse for narrative text, ensuring that educational content is effortless to digest.
*   **The Intentional Scale:** Do not be afraid of the size gap between `display-lg` (3.5rem) and `body-lg` (1rem). This "Typographic Tension" is what creates the high-end editorial feel.

---

## 4. Elevation & Depth

We convey importance through **Tonal Layering** rather than structural shadows.

*   **The Layering Principle:** Depth is a result of stacking. A `surface-container-highest` element sitting on a `surface` background provides enough contrast to indicate elevation without a shadow.
*   **Ambient Shadows:** Where a "floating" effect is mandatory (e.g., a primary CTA or a dropdown), use an ultra-diffused shadow: `box-shadow: 0 20px 40px rgba(26, 28, 28, 0.05)`. The shadow must be a tinted version of `on_surface`, never pure black.
*   **The Ghost Border:** If a boundary is required for accessibility, use `outline_variant` (#e6bdb7) at **15% opacity**. This creates a "suggestion" of a border rather than a hard line.

---

## 5. Components

### Navigation
Maintain the simple horizontal layout from the mockup. Use `label-md` for links, with a `primary` (#920007) underline animation for the active state. The navigation should utilize the **Glassmorphism** rule when the user scrolls, blurring the content beneath it.

### Buttons
*   **Primary:** Solid `primary` background. Use `xl` roundedness (1.5rem) for a modern, approachable feel. No border.
*   **Secondary:** `surface-container-highest` background with `on_surface` text. This feels integrated rather than "added on."

### Cards
Cards must never have a border. Use `surface-container-lowest` on a `surface-container-low` background. 
*   **Spacing:** Use `spacing.8` (2.75rem) for internal padding to ensure the "Airy" atmosphere is maintained.
*   **Verticality:** Forbid divider lines. Use `spacing.10` or `spacing.12` to separate content blocks within a card.

### Input Fields
*   **Resting:** `surface-container-low` background with a `Ghost Border`.
*   **Active:** Transition to a `primary` Ghost Border (20% opacity) and use a soft 4% `primary` glow.

---

## 6. Do's and Don'ts

### Do:
*   **DO** use whitespace as a functional element. If a section feels crowded, double the spacing value (e.g., move from `spacing.10` to `spacing.20`).
*   **DO** use the `primary` red sparingly. It is a "High-Value" color; if it appears in more than 5% of the screen area, its impact is lost.
*   **DO** use the `surface` tokens to create "zones" of information.

### Don't:
*   **DON'T** use 1px solid black or grey borders. This instantly kills the "High-End" feel.
*   **DON'T** use traditional drop shadows. Use tonal shifts or ambient, low-opacity shadows only.
*   **DON'T** center-align long blocks of body text. Maintain left-alignment for `Manrope` text to ensure readability and an editorial look.
*   **DON'T** use "Pure Black" (#000000) for text. Use `on_background` (#1a1c1c) to keep the contrast sophisticated and easy on the eyes.