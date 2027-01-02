# 0001 Domain boundaries and API ownership

Accepted

## Ownership

Group business code by domain and bounded context. Each context owns its data, migrations and business rules. Workloads may share private code within a context and deploy independently. Never read another context's tables or import its implementation. Allow shared business kernels only through an explicit architecture decision.

Use one primary language per context. Document exceptions for specialized workloads. Bazel with Bzlmod is the primary build system for Go, Python, Java, TypeScript and C++. Retain useful native manifests. iOS uses Xcode and Swift Package Manager. Android uses Gradle and Android Studio.

## Communication

Use gRPC for synchronous calls between services and versioned events for asynchronous integration. Own Protobuf, GraphQL SDL, OpenAPI and event schemas independently under contracts/<domain>/<context>. Generate clients at build time or publish versioned SDKs for native and external consumers. Keep generated sources out of Git.

First-party clients normally use the API gateway and Federation router. Use REST for partners where appropriate. Add a product BFF only for specific server-side client requirements. Keep business authorization in the service.

Align subgraphs with schema ownership. Prefer Go with gqlgen and support TypeScript with Apollo Server. Embed when release and scaling needs match. Deploy separately for independent scaling or a different runtime. Resolvers validate, batch, map and delegate to the application layer or public RPCs. Keep business decisions and database access out of resolvers.

## Enforcement

Default to private Bazel targets. Explicitly grant access to approved contract and technical library consumers. CI checks context metadata, directory naming and Bazel dependency paths. Native imports, schema compatibility, English usage and deployment isolation still require review until dedicated checks exist.
