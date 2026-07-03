---
name: Serene Tonalism
colors:
  surface: '#f8f9fd'
  surface-dim: '#d9dade'
  surface-bright: '#f8f9fd'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f3f7'
  surface-container: '#edeef2'
  surface-container-high: '#e7e8ec'
  surface-container-highest: '#e1e2e6'
  on-surface: '#191c1f'
  on-surface-variant: '#454650'
  inverse-surface: '#2e3134'
  inverse-on-surface: '#eff1f5'
  outline: '#767681'
  outline-variant: '#c6c5d2'
  surface-tint: '#4c5a9d'
  primary: '#4c5a9d'
  on-primary: '#ffffff'
  primary-container: '#a7b5ff'
  on-primary-container: '#364486'
  inverse-primary: '#b9c3ff'
  secondary: '#366758'
  on-secondary: '#ffffff'
  secondary-container: '#b6ebd8'
  on-secondary-container: '#3a6c5d'
  tertiary: '#745945'
  on-tertiary: '#ffffff'
  tertiary-container: '#d5b29b'
  on-tertiary-container: '#5d4432'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dde1ff'
  primary-fixed-dim: '#b9c3ff'
  on-primary-fixed: '#001257'
  on-primary-fixed-variant: '#334283'
  secondary-fixed: '#b9eedb'
  secondary-fixed-dim: '#9dd1bf'
  on-secondary-fixed: '#002018'
  on-secondary-fixed-variant: '#1c4f41'
  tertiary-fixed: '#ffdcc4'
  tertiary-fixed-dim: '#e3c0a8'
  on-tertiary-fixed: '#2a1708'
  on-tertiary-fixed-variant: '#5a422f'
  background: '#f8f9fd'
  on-background: '#191c1f'
  surface-variant: '#e1e2e6'
typography:
  display:
    fontFamily: Manrope
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Manrope
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Manrope
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
  headline-md:
    fontFamily: Manrope
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  body-lg:
    fontFamily: Be Vietnam Pro
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Be Vietnam Pro
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-sm:
    fontFamily: Hanken Grotesk
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 8px
  xs: 4px
  sm: 12px
  md: 24px
  lg: 48px
  xl: 80px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 64px
---

## Brand & Style

The design system is centered on a philosophy of "Calm Precision." It targets a demographic that values clarity, mental breathing room, and a gentle aesthetic that reduces cognitive load. By moving away from high-energy vibrance toward a desaturated, mild pastel palette, the UI evokes feelings of tranquility, focus, and approachability.

The design style is **Modern Minimalism** infused with **Soft Tonalism**. It prioritizes generous white space, intentional alignment, and a sophisticated use of color as a functional whisper rather than a loud command. The interface should feel light, almost weightless, utilizing subtle depth to guide the user's eye without creating visual clutter.

## Colors

This design system utilizes a "Soft-Focus" palette. The primary indigo has been evolved into a **Periwinkle Pastel**, providing a clear but gentle accent for interactive elements. 

- **Primary (Periwinkle):** Used for main actions and active states.
- **Secondary (Mint):** Used for success states and refreshing highlights.
- **Tertiary (Pale Peach):** Used for gentle warnings or warm decorative accents.
- **Neutral:** A cool-tinted off-white serves as the canvas, preventing the "starkness" of pure white.

Readability is maintained by ensuring text elements remain high-contrast against the pastel backgrounds, utilizing a deep charcoal for primary type rather than pure black.

## Typography

The typography strategy balances structural geometry with humanist warmth. **Manrope** provides a modern, balanced framework for headings, while **Be Vietnam Pro** offers a friendly and contemporary feel for long-form content. 

To maintain the "clean" aesthetic, line heights are intentionally airy. Display and headline styles use slightly tighter letter spacing to maintain visual tension, while labels utilize increased tracking for maximum legibility at small sizes.

## Layout & Spacing

The design system employs a **Fluid Grid** based on an 8px square rhythm. Layouts should prioritize "macro-spacing"—using large gaps (48px+) between major sections to emphasize the minimalist intent.

- **Desktop:** 12-column grid with a max-width of 1280px.
- **Tablet:** 8-column grid with 24px gutters.
- **Mobile:** 4-column grid with 16px margins.

Padding within components should be generous, ensuring that pastel-colored containers have enough internal "breath" to feel soft rather than cramped.

## Elevation & Depth

Elevation is achieved through **Tonal Layering** and **Ambient Shadows**. Instead of harsh black shadows, this design system uses shadows tinted with the primary or neutral-dark hues at very low opacities (3-8%).

1.  **Level 0 (Base):** The neutral background.
2.  **Level 1 (Cards):** Subtly raised with a 1px border in a slightly darker pastel shade.
3.  **Level 2 (Dropdowns/Modals):** High-diffusion shadows (20px-30px blur) to create a "floating" effect without heavy lines.
4.  **Glassmorphism:** Used sparingly for sticky headers and navigation bars, using a `backdrop-filter: blur(12px)` and a semi-transparent white tint.

## Shapes

The shape language is consistently **Rounded**. Sharp corners are avoided to maintain the friendly and safe emotional response of the pastel theme.

- **Standard Buttons & Inputs:** 0.5rem (8px) radius.
- **Large Cards & Containers:** 1rem (16px) radius.
- **Feature Modules:** 1.5rem (24px) radius.

Interactive elements should feel "pill-like" when they are small (chips/tags) and "soft-rectangles" when they are structural.

## Components

### Buttons
Primary buttons use a solid pastel periwinkle fill with white or deep charcoal text. Secondary buttons use a ghost style with a 1.5px border in the primary color. Hover states should involve a subtle shift in saturation rather than a change in brightness.

### Input Fields
Inputs are defined by a light neutral fill and a soft border. On focus, the border transitions to the primary periwinkle with a subtle outer glow (4px spread).

### Cards
Cards should not have heavy borders. Instead, use a combination of a very thin neutral-200 border and a soft ambient shadow. If the card contains "Mint" or "Peach" content, the background of the card itself can take on a 5% opacity tint of that color.

### Chips & Tags
These use the "Pill" shape (Full Rounding). They should utilize the pastel secondary (Mint) or tertiary (Peach) colors with text that is 30% darker than the background fill to ensure accessibility.

### Lists
Lists should be separated by whitespace and soft tonal changes rather than horizontal rules whenever possible. If rules are necessary, they should be high-transparency neutrals.