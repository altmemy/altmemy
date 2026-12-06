<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Mushtak Altmemy · مشتاق التميمي — Software developer · مطور برمجيات">
</picture>

I build backend services, mobile apps, and the tooling around them. I work independently and like to own a product end to end: the idea, the interface, the apps, and the servers they run on. These days, most of my time goes into Ghurar, an app for reading classical Arabic poetry.

<p dir="rtl" lang="ar">أبني الأنظمة الخلفية وتطبيقات الجوال والأدوات المساندة لها. أعمل مستقلا، وأحب أن أتولى المنتج من أوله إلى آخره: الفكرة والواجهة والتطبيقات والخوادم التي تعمل عليها. وأمضي معظم وقتي هذه الأيام في تطوير «غُرَر»، تطبيق لقراءة الشعر العربي الكلاسيكي.</p>

## Ghurar · غُرَر

<a href="https://ghurar.app"><img src="assets/ghurar.png" width="96" height="96" align="right" alt="Ghurar app icon"></a>

A digital anthology of classical Arabic poetry, from pre-Islamic times to the modern era: more than 158,000 poems by over 5,000 poets. You can browse by poet, era, meter, rhyme, or theme; search the full text; and memorize what you love with spaced repetition. It's free to read on iPhone, iPad, Android, and the web.

I build all of it myself: the product and design, the iOS and Android apps, the website, the text pipeline, and the backend. The apps share a Kotlin Multiplatform core, with SwiftUI on iOS and Jetpack Compose on Android.

[App Store](https://apps.apple.com/app/id6778521798) · [Google Play](https://play.google.com/store/apps/details?id=dev.s4j.ghurar) · [ghurar.app](https://ghurar.app) · [@Ghurarapp](https://x.com/Ghurarapp)

## Lubab · لُباب

<a href="https://lubab.io"><img src="assets/lubab.png" width="96" height="96" align="right" alt="Lubab app icon"></a>

A calmer plan for your day. Lubab plans around what's already decided, like lectures, shifts, and rotating rotas, then helps you fit your tasks into the hours that are actually left. When the day runs away from you, Rescue Mode shows a lighter version of it and explains every change, and nothing moves until you approve it. Focus sessions block the apps that distract you, and an AI assistant turns a photo of a timetable, a PDF, or a voice note into draft tasks for you to review. It's written in Arabic and English, with a choice of the Gregorian or Hijri (Umm al-Qura) calendar.

Like Ghurar, it's built on Kotlin Multiplatform, with SwiftUI on iOS and Jetpack Compose on Android, and Supabase behind it. Coming soon to the App Store and Google Play.

[lubab.io](https://lubab.io)

## Running in production

**Telegram admin bot.** Moderation for Telegram groups: warnings, mutes, bans, anti-spam, and flood control. New members accept the rules before they can post, admins can broadcast to all their groups at once, and the admin panel opens inside Telegram as a Mini App. It supports nine languages and has more than 1,200 users.<br>
<sub>TypeScript · grammY · React · SQLite · Docker · private repository</sub>

**Self-hosted platform.** The server my projects run on, managed end to end with Ansible: Docker Compose services behind a tunnel and a reverse proxy, isolation between projects, PostgreSQL with encrypted off-site backups and regular restore drills, and monitoring with alerts.<br>
<sub>Ansible · Docker · PostgreSQL · private repository</sub>

## Open source

**[claude-code-templates](https://github.com/altmemy/claude-code-templates).** Project templates for Claude Code, covering web, backend, and mobile apps. Each comes set up with seven agents, five skills, five rules, and four hooks, with docs in English and Arabic.<br>
<sub>Next.js · Spring Boot · Flutter</sub>

**[Spring Project Boilerplate](https://github.com/altmemy/spring-project-boilerplate).** A VS Code extension that scaffolds a Spring Boot project and turns an entity into a full CRUD stack, with the repository, service, and controller wired together.<br>
<sub>TypeScript · [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=altmemy.spring-project-boilerplate)</sub>

**[HumanAI Tracker](https://github.com/altmemy/humanai-tracker).** A VS Code extension that shows how your coding time splits between writing code yourself and writing it with AI assistance.<br>
<sub>TypeScript · [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=altmemy.humanai-tracker)</sub>

## Toolbox

<table>
  <tr><td><b>Languages</b></td><td>Kotlin · Swift · TypeScript · Java · Python</td></tr>
  <tr><td><b>Mobile</b></td><td>Kotlin Multiplatform · SwiftUI · Jetpack Compose</td></tr>
  <tr><td><b>Backend</b></td><td>Spring Boot · PostgreSQL · Supabase</td></tr>
  <tr><td><b>Web</b></td><td>Next.js · React · Cloudflare Workers</td></tr>
  <tr><td><b>Infrastructure</b></td><td>Docker · Ansible · Cloudflare</td></tr>
  <tr><td><b>AI</b></td><td>Claude API · OpenAI API</td></tr>
</table>

## Elsewhere

On Telegram I run [Programmers' Coffee (قهوة مبرمجين)](https://t.me/codei8), an Arabic tech channel with more than 14,000 subscribers.

[X](https://x.com/altmemy199) · [LinkedIn](https://www.linkedin.com/in/altmemy/) · [Instagram](https://www.instagram.com/altmemy199/) · [Telegram](https://t.me/altmemy19)
