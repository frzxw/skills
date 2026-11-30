# Platforms and infrastructure

Deploy, database, payments, edge and observability platforms with their MCP servers.

Back to the [catalog](../README.md).

## Plugins

| Plugin                                  | Skills | Agents | Commands |
| --------------------------------------- | ------ | ------ | -------- |
| [cloudflare](#cloudflare)               | 24     | 0      | 0        |
| [expo](#expo)                           | 24     | 0      | 0        |
| [grafana-cloud-mcp](#grafana-cloud-mcp) | 1      | 0      | 0        |
| [neon](#neon)                           | 8      | 0      | 0        |
| [render](#render)                       | 21     | 1      | 2        |
| [sentry](#sentry)                       | 8      | 0      | 0        |
| [stripe](#stripe)                       | 11     | 0      | 2        |
| [supabase](#supabase)                   | 2      | 0      | 0        |
| [upstash](#upstash)                     | 14     | 0      | 0        |
| [vercel](#vercel)                       | 50     | 3      | 5        |

### cloudflare

Build, test, and deploy applications on Cloudflare with platform guidance Skills and the Cloudflare MCP
server.

v1.0.4 · Cloudflare · [source](https://github.com/cloudflare/skills) · Apache-2.0 · installed from: Plugin
directory

Skills (24):

- `cloudflare:agents-sdk`: Build, debug, or review Cloudflare Agents SDK applications using the agents
  package.
- `cloudflare:artifacts`: Build, debug, or review code that uses Cloudflare Artifacts, Git-compatible
  versioned storage, from Workers, the REST API, or Git clients.
- `cloudflare:basin`: Build and troubleshoot Cloudflare Basin analytics workflows with Basin Pipelines,
  Basin Catalog, and Basin SQL.
- `cloudflare:cf-cli`: Cloudflare's official cf CLI (beta) for the public Cloudflare API and Workers
  projects.
- `cloudflare:cloudflare-app-bootstrap`: Get a Cloudflare Workers app to a working local request by
  connecting its bindings, secrets, and initial data, then verifying real application behavior.
- `cloudflare:cloudflare-email-service`: Implement or troubleshoot Cloudflare Email Sending and Email
  Routing integrations and their delivery configuration.
- `cloudflare:cloudflare-one-migrations`: Assess and plan migrations from existing VPN, SWG, or SASE
  platforms to Cloudflare One, including policy mapping, parity gaps, and rollout.
- `cloudflare:cloudflare-one`: Design, configure, troubleshoot, or review Cloudflare One Zero Trust and SASE
  deployments. Use cloudflare-one-migrations for migration planning from other vendors.
- `cloudflare:cloudflare`: Discover and choose Cloudflare products for apps, APIs, AI agents, storage,
  networking, and security.
- `cloudflare:durable-objects`: Build, debug, or review Cloudflare Durable Objects code for persistent state
  and coordination.
- `cloudflare:flagship`: Build, debug, or review code that uses Cloudflare Flagship feature flags from
  Workers, OpenFeature SDKs, the evaluation API, or Wrangler.
- `cloudflare:frameworks-on-cloudflare`: Build, migrate, and deploy web-framework applications on Cloudflare
  Workers.
- `cloudflare:gateway-workers`: Build, debug, or review Cloudflare Workers invoked by the Forward action in
  Gateway HTTP policies, including the GatewayMiddleware entrypoint, Gateway types, context…
- `cloudflare:k2`: Build and troubleshoot Cloudflare K2 or K2 Streams durable logs.
- `cloudflare:nextjs-on-cloudflare`: Build, migrate, and deploy Next.js apps on Cloudflare Workers with
  vinext.
- `cloudflare:sandbox-migrate-to-next`: Migrate Cloudflare Sandbox apps from stable @cloudflare/sandbox to
  @cloudflare/sandbox@next (SDK 1.0 preview). Use sandbox-next for apps already on the preview.
- `cloudflare:sandbox-next`: Build or maintain Cloudflare Sandbox apps on @cloudflare/sandbox@next (SDK 1.0
  preview). Use sandbox-migrate-to-next when porting a stable app.
- `cloudflare:sandbox-stable`: Build or maintain Cloudflare Sandbox apps on the stable @cloudflare/sandbox
  package.
- `cloudflare:turnstile-spin`: Set up, repair, or migrate to Cloudflare Turnstile bot verification in an
  existing frontend and backend, including server-side Siteverify.
- `cloudflare:web-perf`: Audit, diagnose, or optimize website loading and interaction performance, Core Web
  Vitals, and Lighthouse performance scores.
- `cloudflare:workers-best-practices`: Cloudflare Workers best practices for production applications. Use
  when writing, reviewing, or configuring Workers.
- `cloudflare:workers-development`: Run, inspect, and debug Cloudflare Workers during local development with
  cf dev, wrangler dev, or the Cloudflare Vite plugin, using Local Explorer to read and seed…
- `cloudflare:workers-profiling`: Profile or debug CPU usage and memory allocation in deployed Cloudflare
  Workers and Durable Objects. Then use this information to optimize your code.
- `cloudflare:wrangler`: Run or troubleshoot Wrangler CLI commands in projects that have a wrangler.jsonc,
  wrangler.json, or wrangler.toml file, including local development, Previews…

MCP servers: `cloudflare`

### expo

Official Expo skills for building, deploying, upgrading, and debugging Expo apps

v1.12.5 · Expo Team · installed from: Plugin directory

Skills (24):

- `expo:eas-app-stores`: EAS service (paid). Deploy Expo apps to the app stores with EAS - build and submit
  to the iOS App Store, Google Play Store, and TestFlight, configure eas.json build and…
- `expo:eas-hosting`: EAS service (paid). Deploy Expo websites and Expo Router API routes to EAS Hosting -
  export the web bundle, run eas deploy for production and PR preview URLs, manage…
- `expo:eas-observe`: EAS service (paid). Use for anything related to EAS Observe - adding `expo-observe` to
  an Expo project (AppMetricsRoot/ObserveRoot HOC, markInteractive and…
- `expo:eas-simulator`: EAS service (paid). Run and control a user's app on a remote iOS/Android simulator
  hosted on EAS cloud.
- `expo:eas-update-insights`: EAS service (paid). Check the health of published EAS Update: crash rates,
  install/launch counts, unique users, payload size, and the split between embedded and OTA…
- `expo:eas-update`: EAS service (paid). Configure and use EAS Update for over-the-air JavaScript and asset
  updates with expo-updates and EAS CLI.
- `expo:eas-workflows`: EAS service (paid). Helps understand and write EAS workflow YAML files for Expo
  projects.
- `expo:expo-animation`: Framework (OSS). Build animations in React Native and Expo, making the decisions in
  the order that determines whether they feel right — should it animate, which thread…
- `expo:expo-app-clip`: Framework (OSS). Add an iOS App Clip target to an Expo app. Use when the user
  mentions App Clip, AASA, apple-app-site-association, appclips, smart app banner, or wants…
- `expo:expo-brownfield`: Framework (OSS). Integrate Expo and React Native into an existing native iOS or
  Android app.
- `expo:expo-data-fetching`: Framework (OSS). Use when implementing or debugging ANY network request, API
  call, or data fetching.
- `expo:expo-design-system`: Framework (OSS). Build and maintain a design system inside an Expo app - a
  reusable theme of design tokens (color, spacing, typography, radius, shadow, motion), reusable…
- `expo:expo-dev-client`: Framework (OSS). Build and distribute Expo development clients locally or via
  TestFlight for internal testing.
- `expo:expo-dom`: Framework (OSS). Use Expo DOM components to run web code in a webview on native and as-is
  on web. Migrate web code to native incrementally.
- `expo:expo-examples`: Framework (OSS). Expo's official example projects - the expo/examples repo of ~70
  `with-*` integrations (Stripe, Clerk, Supabase, OpenAI, maps, Reanimated, SQLite, Skia…
- `expo:expo-module`: Framework (OSS). Guide for creating and writing Expo native modules and views using
  the Expo Modules API (Swift, Kotlin, TypeScript).
- `expo:expo-native-ui`: Framework (OSS). Build beautiful, native-feeling Expo screens.
- `expo:expo-overview`: Framework (OSS). Entry point and router for every Expo or EAS task.
- `expo:expo-project-structure`: Framework (OSS). Folder structure for a new Expo app. Use when scaffolding
  or laying out a new Expo project with Expo Router, or deciding where a file should live in…
- `expo:expo-router`: Framework (OSS). Navigation and routing for Expo Router. Covers file-based routes,
  groups and dynamic routes, folder organization, Link with previews and context menus…
- `expo:expo-skill-feedback`: Submit feedback on an Expo skill—or Expo itself—and control bundled anonymous
  usage telemetry (off by default / opt-in).
- `expo:expo-ui`: Framework (OSS). Build native UI with the @expo/ui package: real SwiftUI on iOS and
  Jetpack Compose on Android.
- `expo:expo-upgrade`: Framework (OSS). Guidelines for upgrading Expo SDK versions and fixing dependency
  issues
- `expo:expo-web-to-native`: Framework (OSS). Migrate an existing web React app to a native iOS/Android app
  with Expo.

MCP servers: `expo`

Hook events: `PostToolUse`, `UserPromptExpansion`

### grafana-cloud-mcp

For Grafana Cloud: a hosted MCP server with OAuth sign-in for dashboards, metrics, logs, traces, alerts, and
incidents. Nothing to install.

v0.3.2 · Grafana Labs · [source](https://github.com/grafana/ai-marketplace) · Apache-2.0 · installed from:
Plugin directory

Skills (1):

- `grafana-cloud-mcp:grafana-cloud-mcp-tools`: Connect to and use the Grafana Cloud MCP server effectively,
  including natural-language Grafana Assistant questions and observability investigations.

MCP servers: `grafana-cloud`

### neon

Manage your Neon backend with the Neon agent skills and the Neon MCP Server: Lakebase Postgres, branching,
Object Storage, Functions, and the AI Gateway

v2.1.2 · Neon · [source](https://github.com/neondatabase/agent-skills) · Apache-2.0 · installed from: Plugin
directory

Skills (8):

- `neon:neon-ai-gateway`: One API and one credential for frontier and open-source LLMs, built into your Neon
  branch and powered by Databricks.
- `neon:neon-auth`: Add authentication to a new app. Use for "add auth", "add login", Neon Auth (Managed
  Better Auth), identity routing, sign-up, sign-in, password reset, email OTP, magic…
- `neon:neon-functions`: Long-running, serverless Node.js HTTP functions deployed onto your Neon branch,
  with DATABASE_URL injected automatically and compute that runs next to your data.
- `neon:neon-object-storage`: S3-compatible object storage that branches with your Neon project, so files
  and the database stay in sync across every branch.
- `neon:neon-postgres-branches`: Choose and create the right Neon branch type for testing and development.
- `neon:neon-postgres-egress-optimizer`: Diagnose and fix excessive Postgres egress (network data transfer)
  in a codebase.
- `neon:neon-postgres`: Guides and best practices for working with Lakebase Postgres on Neon: connections,
  pooled vs direct, schema migrations, branching, autoscaling, scale-to-zero, instant…
- `neon:neon`: Overview of Neon, a complete set of cloud backend primitives around Lakebase Postgres: Auth,
  Object Storage, Functions, and the AI Gateway.

### render

Deploy, debug, and monitor applications on Render. Includes skills, an agent, slash commands, a render.yaml
validation hook, and the Render MCP server preconfigured over OAuth.

v0.2.2 · Render · [source](https://github.com/render-oss/render-plugin-claude-code) · MIT · installed from:
Plugin directory

Skills (21):

- `render:render-background-workers`: Sets up and configures background workers on Render for queue-based
  job processing.
- `render:render-blueprints`: Authors and validates render.yaml Blueprints for Render infrastructure.
- `render:render-cli`: Installs and uses the Render CLI for deploys, logs, SSH, psql, Blueprint validation,
  and automation.
- `render:render-cron-jobs`: Configures and troubleshoots scheduled tasks on Render using cron job services.
- `render:render-debug`: Debug failed Render deployments by analyzing logs, metrics, and database state.
  Identifies errors (missing env vars, port binding, OOM, etc.) and suggests fixes.
- `render:render-deploy`: Deploy applications to Render by analyzing codebases, generating render.yaml
  Blueprints, and providing Dashboard deeplinks.
- `render:render-disks`: Attaches and manages persistent disks on Render services—mount paths, sizing,
  snapshots, file transfers, and single-instance constraints.
- `render:render-docker`: Builds and deploys Docker containers on Render—Dockerfiles, multi-stage builds,
  Blueprint Docker fields, private registries, layer caching, and platform constraints.
- `render:render-domains`: Configures custom domains and TLS certificates on Render—DNS setup, CNAME
  records, apex domains, wildcard domains, and certificate troubleshooting.
- `render:render-env-vars`: Configures environment variables, secrets, and env groups on Render.
- `render:render-keyvalue`: Provisions and configures Render Key Value (Redis-compatible Valkey 8) instances
  for caching, session storage, and job queues.
- `render:render-mcp`: Connects and configures the Render MCP server for AI coding tools—setup per tool
  (Cursor, Claude Code, Codex), authentication, workspace selection, tool catalog, and…
- `render:render-migrate-from-heroku`: Migrate from Heroku to Render by reading local project files and
  generating equivalent Render services.
- `render:render-monitor`: Monitor Render services in real-time. Check health, performance metrics, logs,
  and resource usage.
- `render:render-networking`: Connects Render services over the private network—internal DNS, service
  discovery, and cross-service communication.
- `render:render-postgres`: Sets up and optimizes Managed PostgreSQL on Render—connection strings (internal
  vs external), creation constraints, storage autoscaling, connection limits, high…
- `render:render-private-services`: Configures Render private services—internal-only apps that accept
  traffic exclusively from other Render services over the private network.
- `render:render-scaling`: Scales Render services—configures autoscaling targets, chooses instance types,
  sets manual instance counts, and optimizes cost.
- `render:render-static-sites`: Deploys and configures static sites on Render''s global CDN—build commands,
  publish paths, SPA routing, redirects, custom headers, and PR previews.
- `render:render-web-services`: Configures Render web services—port binding, TLS, health checks, custom
  domains, auto-deploy, PR previews, persistent disks, and deploy lifecycle.
- `render:render-workflows`: Sets up, develops, tests, and deploys Render Workflows. Covers first-time
  scaffolding (via CLI or manual), SDK installation (Python or TypeScript), task patterns…

Agents (1):

- `render-assistant`: Render deployment specialist that helps with render.yaml authoring, service
  configuration, debugging, and monitoring.

Commands (2):

- `/check-render-status`: Check the health and status of Render services.
- `/deploy-to-render`: Deploy the current project to Render.

MCP servers: `render`

Hook events: `PostToolUse`

### sentry

Sentry Plugin for Claude Code to help with debugging including MCP and skill capabilities.

v1.4.3 · Sentry · [source](https://github.com/getsentry/plugin-claude) · MIT · installed from: Plugin
directory

Skills (8):

- `sentry:sentry-create-alert`: Create Sentry alerts using the workflow engine API. Use when asked to create
  alerts, set up notifications, configure issue priority alerts, or build workflow…
- `sentry:sentry-debug-issue`: Debug and fix a Sentry issue — find it (by link, ID, or search), pull full
  context (stack trace, breadcrumbs, trace, logs), optionally run Seer root-cause / autofix…
- `sentry:sentry-fix-stack-traces`: Make Sentry stack traces readable — upload source maps for
  JavaScript/TypeScript, or debug files for native and mobile (dSYM, ProGuard/R8, NDK symbols, Dart
  obfuscation…
- `sentry:sentry-get-started`: Guided entry point for using Sentry through your agent. Orients you to your
  current setup and, for a new project, sets up Sentry end to end with sane defaults —…
- `sentry:sentry-instrument`: Instrument an application with Sentry — detect the platform, install and
  initialize the SDK if needed, and wire up any signal — error monitoring, tracing/performance…
- `sentry:sentry-otel-exporter-setup`: Configure the OpenTelemetry Collector with Sentry Exporter for
  multi-project routing and automatic project creation.
- `sentry:sentry-setup-releases`: Set up Sentry releases and deploy tracking — tag events with a version and
  environment, create the release in CI with its commits, and wire up suspect commits and code…
- `sentry:sentry-snapshots-cocoa`: Full Sentry Snapshots setup for Apple/Cocoa projects. Use when asked to
  "setup SnapshotPreviews", "setup Apple snapshot testing", "upload Apple snapshots to Sentry"…

### stripe

Stripe development plugin for Claude

v0.15.3 · Stripe · [source](https://github.com/stripe/ai) · MIT · installed from: Plugin directory

Skills (11):

- `stripe:connect-recommend`: Use this skill when the user asks about Stripe Connect configuration, charge
  patterns, Dashboard access, or how to get started with Connect, is building a marketplace…
- `stripe:connect-required-verification-information`: Use this skill when the user asks what information a
  Stripe Connect connected account must provide for verification, onboarding, KYC, or account requirements
- `stripe:metronome`: Guides Metronome usage-based billing integration decisions — event ingestion (single
  and batch, idempotency, billable metrics), contract design (rate cards, overrides…
- `stripe:stripe-apps`: Build, modify, or review Stripe Apps and extensions using the relevant documentation
  and reference guides.
- `stripe:stripe-best-practices`: Guides Stripe integration decisions across development and test
  environment planning (separate sandboxes vs the shared test mode sandbox), API selection (Checkout…
- `stripe:stripe-bfcm-dashboard`: Builds a Black Friday and Cyber Monday (BFCM) season dashboard of
  payments, customers, and recurring revenue from the connected Stripe MCP account, as a hosted dashboard…
- `stripe:stripe-directory`: Helps find and compare external providers or look up a named organization. Use
  it to identify documented ways to pay, donate, subscribe, book, provision, or integrate.
- `stripe:stripe-docs`: Use when the user or agent needs to read, search, or look up Stripe documentation or
  API reference. Prefer this over curl or WebFetch for any docs.stripe.com content.
- `stripe:stripe-implementation-planner`: Plans Stripe product selection and integration architecture for an
  initial Stripe setup or a material expansion of an existing setup.
- `stripe:stripe-pay`: Helps users send funds to another Stripe business, transfer money to a Stripe Profile
  handle or network ID, or ask whether an agent can pay a Stripe business.
- `stripe:stripe-projects`: Use when the user wants to provision infrastructure or third-party services
  using Stripe Projects.

Commands (2):

- `/explain-error`: Explain Stripe error codes and provide solutions with code examples
- `/test-cards`: Display Stripe test card numbers for various testing scenarios

MCP servers: `stripe`

Hook events: `PostToolBatch`, `PostToolUse`, `PostToolUseFailure`, `SessionStart`, `UserPromptSubmit`

### supabase

Official Supabase plugin for Claude Code with bundled Supabase skills and MCP access for project management,
database work, auth, storage, and Postgres best practices.

v0.1.17 · Supabase · [source](https://github.com/supabase-community/supabase-plugin) · MIT · installed from:
Plugin directory

Skills (2):

- `supabase:supabase-postgres-best-practices`: Postgres best practices maintained by Supabase, for Postgres
  running anywhere.
- `supabase:supabase`: Use when doing ANY task involving Supabase. Triggers: Supabase products (Database,
  Auth, Edge Functions, Realtime, Storage, Vectors, Cron, Queues)

### upstash

The Upstash MCP server plus agent skills for every Upstash SDK and CLI — Redis, QStash, Workflow, Box, Blob,
Ratelimit, Vector, and Search.

v1.2.6 · Upstash · [source](https://github.com/upstash/skills) · MIT · installed from: Plugin directory

Skills (14):

- `upstash:upstash-blob-js`: Work with the @upstash/blob TypeScript/JavaScript SDK for S3-compatible object
  storage with direct browser uploads, presigned URLs, multipart, and signed reads.
- `upstash:upstash-box-cli`: Drive an Upstash Box (a remote sandboxed workspace) from the terminal with the
  `box` CLI.
- `upstash:upstash-box-js`: Work with the @upstash/box TypeScript/JavaScript SDK for sandboxed cloud
  containers with AI agents, shell, filesystem, git, cron schedules, snapshots, and a headless…
- `upstash:upstash-box-py`: Work with the upstash-box Python SDK for sandboxed cloud containers with AI
  agents, shell, filesystem, git, cron schedules, snapshots, and a headless browser.
- `upstash:upstash-box-remote-work`: Do work in an Upstash Box, a sandboxed cloud container driven through
  the remote Upstash MCP server (mcp.upstash.com), instead of on the local machine.
- `upstash:upstash-cli`: Run the Upstash CLI (`upstash`) from a terminal, shell script, or CI job when no
  Upstash MCP tools are in the session.
- `upstash:upstash-qstash-js`: Work with the @upstash/qstash TypeScript/JavaScript SDK, an HTTP-based
  message queue, task scheduler, and background job system for serverless and edge runtimes…
- `upstash:upstash-ratelimit-js`: Rate limiting for serverless and edge apps with the @upstash/ratelimit
  TypeScript/JavaScript SDK backed by Upstash Redis.
- `upstash:upstash-redis-js`: Work with the @upstash/redis TypeScript/JavaScript SDK, a serverless
  HTTP-based Redis client for Next.js, Vercel, Cloudflare Workers, edge runtimes, and Node.js.
- `upstash:upstash-redis-start`: Provision a zero-config, no-signup, temporary Upstash Redis database for an
  AI agent with a single POST to with no account, API key, or SDK setup required.
- `upstash:upstash-search-js`: Work with the @upstash/search TypeScript/JavaScript SDK, a serverless
  full-text and semantic search database with built-in reranking.
- `upstash:upstash-vector-js`: Work with the @upstash/vector TypeScript/JavaScript SDK, a serverless vector
  database for embeddings, similarity search, semantic search, and RAG (retrieval-augmented…
- `upstash:upstash-workflow-js`: Work with the @upstash/workflow TypeScript/JavaScript SDK for durable,
  long-running workflows in serverless functions, multi-step processes that survive timeouts…
- `upstash:upstash`: Work with any Upstash product, SDK, or tool, including serverless Redis (caching,
  sessions, leaderboards, key-value storage), Ratelimit (rate limiting and throttling)…

### vercel

Build and deploy web apps and agents

v0.57.0 · Vercel · [source](https://github.com/vercel/vercel-plugin) · Apache-2.0 · installed from: Plugin
directory

Skills (50):

- `vercel:access-protected-vercel-deployment`: Access and test Vercel deployments protected by Vercel
  Authentication, SSO, or Deployment Protection.
- `vercel:ai-gateway`: Vercel AI Gateway guidance for setup, model discovery, authentication, routing,
  fallbacks, virtual models, evaluation models, BYOK, budgets, spend reporting…
- `vercel:ai-sdk`: Vercel AI SDK expert guidance. Use when building AI-powered features — chat interfaces,
  text generation, structured output, tool calling, agents, MCP integration…
- `vercel:ai-sdk`: Answer questions about the AI SDK and help build AI-powered features.
- `vercel:auth`: Authentication integration guidance — Clerk (native Vercel Marketplace), Better Auth,
  Descope, and Auth0 setup for Next.js applications, plus Sign in with Vercel, Vercel…
- `vercel:bootstrap`: Project bootstrapping orchestrator for repos that depend on Vercel-linked resources
  (databases, auth, and managed integrations).
- `vercel:botid`: Protect specific routes and server actions from bots in code with Vercel BotID (`botid`
  npm package).
- `vercel:build-agents`: Default guidance for building AI agents. Use for generic requests to build, create,
  scaffold, design, architect, or implement an AI agent, agent app, tool-calling agent…
- `vercel:cdn-caching`: Debug Vercel CDN caching — cache hit rate, stale content, revalidation behavior, ISR
  - PPR, per-request cache reasons (cacheReason) and PPR state (ppr_state), and costs.
- `vercel:chat-sdk`: Vercel Chat SDK expert guidance. Use when building multi-platform chat bots — Slack,
  Telegram, Microsoft Teams, Discord, Google Chat, GitHub, Linear — with a single…
- `vercel:chat-sdk`: Build multi-platform chat bots with Chat SDK (`chat` npm package).
- `vercel:client-side-security`: Protect what runs in your users' browsers on Vercel with a
  Content-Security-Policy header and Page Integrity script monitoring.
- `vercel:create-a-backend`: Backend architecture guidance. Use when planning, building, or migrating an API
  or backend
- `vercel:custom-metrics`: Emit and query Vercel Custom Metrics. Use proactively whenever you write or
  change server code that runs as a Vercel Function (route handlers, API routes, server…
- `vercel:daemons`: Vercel Daemons guidance — long-running background workers built from a Dockerfile and
  declared under the `daemons` key in vercel.json.
- `vercel:deployments-cicd`: Vercel deployment and CI/CD expert guidance. Use when deploying, promoting,
  rolling back, inspecting deployments, building with --prebuilt, or configuring CI workflow…
- `vercel:domains`: Search, register, connect, transfer, and renew domain names on Vercel using the CLI or
  Domains Registrar API.
- `vercel:env-vars`: Vercel environment variable expert guidance. Use when working with .env files, vercel
  env commands, Secret or Config variable types, OIDC tokens, or managing…
- `vercel:eve`: eve framework guidance for durable AI agents and agent-powered applications.
- `vercel:eve`: Build durable backend AI agents with the eve framework. Use when creating, editing, or
  debugging an eve project — agent instructions, skills, tools, connections…
- `vercel:flags-sdk`: Implement feature flags in Next.js or SvelteKit code with the Flags SDK (`flags` npm
  package).
- `vercel:flags-sdk`: Implement feature flags in Next.js or SvelteKit code with the Flags SDK (`flags` npm
  package).
- `vercel:is-agentic`: Score how ready a website, domain, or public MCP endpoint is for AI agents using Is
  Agentic, and read or act on the resulting report.
- `vercel:is-agentic`: Score how ready a website, domain, or public MCP endpoint is for AI agents using Is
  Agentic, and read or act on the resulting report.
- `vercel:knowledge-update`: Corrects outdated LLM knowledge about the Vercel platform and introduces new
  products. Injected at session start.
- `vercel:marketplace`: Vercel Marketplace expert guidance — discovering, installing, and managing
  third-party integrations via the `vercel integration` CLI.
- `vercel:microfrontends`: Guide for building, configuring, and deploying microfrontends on Vercel.
- `vercel:offload-to-sandbox`: Offload heavy builds, full test suites and parallel experiments from the
  local machine to Vercel Sandboxes with the `vercel sandbox` CLI.
- `vercel:queues`: Vercel Queues guidance — durable topics with at-least-once delivery, independent consumer
  groups, retries, delays, and idempotency keys via @vercel/queue (JS) or…
- `vercel:react-best-practices`: Vercel's React and Next.js performance rules (70 rules in 8 categories
  ordered by impact - eliminating waterfalls, bundle size, server-side performance, client-side data…
- `vercel:vercel-react-best-practices`: React and Next.js performance optimization guidelines from Vercel
  Engineering.
- `vercel:routing-middleware`: Vercel Routing Middleware guidance — request interception before cache,
  rewrites, redirects, personalization. Works with any framework.
- `vercel:runtime-cache`: Vercel Runtime Cache API guidance — ephemeral per-region key-value cache with
  tag-based invalidation. Shared across Functions, Routing Middleware, and Builds.
- `vercel:vercel-agent`: Vercel Agent guidance — dashboard and Slack chat, code review, Security Review,
  production investigation, approved actions, and product installation.
- `vercel:vercel-cli`: Vercel CLI expert guidance. Use when deploying, managing environment variables,
  linking projects, viewing logs, querying metrics, debugging a deployed app on Vercel…
- `vercel:vercel-cli`: Deploy, manage, inspect, and troubleshoot Vercel projects from the command line.
- `vercel:vercel-connect`: Vercel Connect expert guidance for securely obtaining scoped credentials for
  third-party services on behalf of apps or users.
- `vercel:vercel-firewall`: Vercel Firewall expert guidance — automatic DDoS mitigation, the Vercel WAF
  (custom rules, IP blocking, managed rulesets, rate limiting), Attack Mode, system bypass, bot…
- `vercel:vercel-flags`: Feature flags, A/B tests, and gradual rollouts with Vercel Flags, in any app or
  framework.
- `vercel:vercel-flags`: Feature flags, A/B tests, and gradual rollouts with Vercel Flags, in any app or
  framework.
- `vercel:vercel-functions`: Vercel Functions expert guidance — Node.js/Bun/Python runtimes, Fluid Compute,
  long-duration (30 min) functions, large functions (5 GB bundles), Docker/OCI container…
- `vercel:vercel-sandbox`: Vercel Sandbox guidance — ephemeral Firecracker microVMs for running untrusted
  code safely. Supports AI agents, code generation, and experimentation.
- `vercel:sandbox`: Creates isolated Linux MicroVMs using Vercel Sandbox SDK. Use when building code
  execution environments, running untrusted code, spinning up dev servers, testing in…
- `vercel:vercel-schedules`: Vercel Schedules guidance — run a private function, route, or Vercel Queues
  topic on a cron cadence or once at a set time.
- `vercel:vercel-services`: Configure and troubleshoot Vercel Services for multiple frontends and backends
  in one project.
- `vercel:vercel-storage`: Vercel storage expert guidance — Blob, Global Config (formerly Edge Config), and
  Marketplace storage (Neon Postgres, Upstash Redis).
- `vercel:vercel-tracing`: Set up OpenTelemetry instrumentation for Vercel Tracing and query the resulting
  spans.
- `vercel:verification`: Full-story verification — infers what the user is building, then verifies the
  complete flow end-to-end: browser → API → data → response.
- `vercel:workflow`: Vercel Workflow SDK expert guidance. Use when building durable workflows, long-running
  tasks, API routes or agents that need pause/resume, retries, step-based execution…
- `vercel:workflow`: Creates durable, resumable workflows using Vercel's Workflow SDK.

Agents (3):

- `ai-architect`: Specializes in architecting AI-powered applications on Vercel — choosing between AI SDK
  patterns, configuring providers, building agents, setting up durable workflows…
- `deployment-expert`: Specializes in Vercel deployment strategies, CI/CD pipelines, preview URLs,
  production promotions, rollbacks, environment variables, and domain configuration.
- `performance-optimizer`: Specializes in optimizing Vercel application performance — Core Web Vitals,
  rendering strategies, caching, image optimization, font loading, edge computing, and bundle…

Commands (5):

- `/_conventions`
- `/bootstrap`: Bootstrap a repository with Vercel-linked resources by running preflight checks,
  provisioning integrations, verifying env keys, and then executing db/dev startup…
- `/deploy`: Deploy the current project to Vercel. Pass "prod" or "production" as argument to deploy to
  production. Default is preview deployment.
- `/env`: Manage Vercel environment variables. Commands include list, pull, add, remove, and diff.
- `/status`: Show the status of the current Vercel project — recent deployments, linked project info, and
  environment overview.

MCP servers: `vercel`

Hook events: `PostToolUse`, `SessionEnd`, `SessionStart`
