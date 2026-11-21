# Project Plan: khu-portfolio

**Status**: Approved
**Created**: 2026-11-22
**Mode**: NEW
**Deployment Choice**: Vercel visual preview (`vercel-preview`)

## 1. Project Overview

Build a responsive, warm, and personal portfolio for Floriean N. Khu, a BS Computer Science student at Palawan State University – Rizal Campus, based in Rizal, Palawan. The approved implementation is Django 5.0.4 with HTML, CSS, and vanilla JavaScript, rendered as a server-side portfolio with Home, About, Skills, Projects, and Contact views. The contact form must validate user input and function locally.

**App Type**: SPA + API

**Owner**: Floriean N. Khu
**Education**: BS Computer Science, Palawan State University – Rizal Campus
**Location**: Rizal, Palawan
**Contact**: florieankhu@gmail.com

## 2. Services

| Service | Technology | Responsibility |
|---|---|---|
| Portfolio Website | Django 5.0.4, HTML, CSS, vanilla JavaScript | Server-rendered pages, portfolio content, validated contact-form processing, and static asset delivery |

- Keep the supplied portrait unchanged; implementation must reuse it as provided and must not modify or replace the image.
- Use recognizable Django, JavaScript, HTML, and CSS logos where appropriate.
- Use Figma, Photoshop, and video-editing tool logos or recognizable marks for the design-tools content.
- Keep custom typography, warm cream/peach/brown colors, and a responsive layout.

## 3. Data Stores

**SQLite** will be used locally for Django and contact-form data.

- SQLite is a local development data store and is not persistent on Vercel.
- The Vercel preview must not promise durable contact-message storage or rely on SQLite changes surviving deployments or instances.
- Local contact submissions will be validated and persisted according to the Django model/administration setup.
- No Azure-managed datastore is required for this plan.

## 4. Authentication

No application user login or authenticated API access is required. All portfolio pages and the public contact form remain accessible without signing in.

## 5. API and Routes

| Route | Purpose |
|---|---|
| `/` | Home — introduction, portrait, primary actions, and featured portfolio summary |
| `/about/` | About — biography, education, location, and approved hobbies |
| `/skills/` | Skills — development and design tool groups |
| `/projects/` | Projects — approved project showcase(s) |
| `/contact/` | Contact — validated Django form and direct email link |

The contact form submits to Django, performs server-side validation, and displays accessible success or error feedback locally. No reference-site behavior may be inferred or fabricated.

## 6. Design System & UI

**Component Library**: Plain HTML/CSS custom components

- A warm cream base, soft peach accents, and brown text/dividing lines.
- Custom typography with clear display and body type roles; no external framework dependency is required.
- Responsive navigation and page sections for desktop, tablet, and mobile.
- Reusable cards for skills, hobbies, and project information.
- Accessible form labels, focus states, semantic HTML, validation feedback, and readable contrast.
- The supplied portrait remains visually unchanged and is presented with a tasteful local-asset treatment.

### Bio

“I am a Computer Science student at Palawan State University – Rizal Campus. I am interested in technology, programming, and web development. I enjoy discovering new ideas, exploring digital tools, and learning different things that can help me improve my knowledge and skills. I like creating simple and useful websites while developing my creativity and problem-solving abilities. I believe that every experience gives me a chance to learn something new and become better. My goal is to continue improving my skills and become a successful professional in the field of Computer Science.”

### Hobbies

“When I’m not studying or doing school activities, I enjoy spending my free time doing activities that help me relax and have fun. I also like trying different activities and making memorable experiences.”

- **Listening to Music** — “I enjoy listening to music because it helps me relax and makes my free time more enjoyable.”
- **Watching Movies** — “Watching movies is one of my favorite activities because I enjoy different stories, characters, and entertainment.”
- **Playing Badminton** — “I like playing badminton because it is a fun activity that allows me to stay active and enjoy my time.”
- **Traveling** — “I enjoy traveling and exploring different places because it gives me new experiences and opportunities to discover something interesting.”

### Skills

- Development: Django, JavaScript, HTML, CSS
- Design: Figma, Photoshop, video editing

### Projects

**Scholar Hub**

Showcase Scholar Hub using exactly two supplied screenshots, with no invented features or assumed behavior. Link the project to https://psuscholarhub.netlify.app/ as the external live reference.

## 7. Implementation Plan

1. Create the Django 5.0.4 project structure and preserve SQLite for local persistence.
2. Implement reusable templates and static assets for the warm cream/peach/brown responsive design.
3. Use the supplied portrait unchanged and add recognizable tool logos.
4. Implement Home, About, Skills, Projects, and Contact template views.
5. Add the approved bio, hobbies, skills, and Scholar Hub showcase content.
6. Implement and validate the Django contact form with accessible success/error states.
7. Test responsive layouts and local form behavior.
8. Prepare a Vercel visual preview, while clearly documenting the SQLite persistence caveat.

## 8. Testing and Acceptance Criteria

- Django 5.0.4 runs locally.
- All five portfolio views render and navigation works on desktop and mobile.
- The warm cream/peach/brown design and custom typography are applied consistently.
- The unchanged supplied portrait and recognizable tool logos are visible.
- About and hobby text matches the exact supplied strings.
- Scholar Hub displays two screenshots and the exact external link.
- The Django contact form rejects invalid submissions and confirms valid submissions locally.
- No unapproved reference-site behavior is presented.
- A Vercel preview shows the application; SQLite writes are not assumed to persist there.

## 9. Deployment and Hosting

The selected deployment mode is `vercel-preview` for Vercel visual preview only. PythonAnywhere full deployment is not selected.

- Deployment configuration must account for a Django application in the preview environment.
- SQLite may be used locally only.
- **Caveat:** SQLite data is not persistent on Vercel.
- No database migration or cloud data-store migration is implied for the Vercel preview.

## 10. Risks and Assumptions

- Vercel preview instances may be read-only or ephemeral for local SQLite writes.
- Contact submissions should therefore be treated as local-only unless a persistent external database and delivery integration are separately approved.
- The implementation must avoid fabricating Scholar Hub features or behavior beyond the supplied screenshots and link.
- The supplied portrait and two Scholar Hub screenshots must be preserved from approved source assets; this planning update does not copy or alter image files.
