# Changelog

## 0.1.0 (2026-12-27)


### ⚠ BREAKING CHANGES

* CalDAV no longer accepts the account password, and existing app passwords are removed (only their Argon2 hash was known); users create new ones under the account settings.

### Features

* attach files and links to events, duplicate events, and show them as free or busy ([024d349](https://github.com/marank/meanwhile/commit/024d34938f6a73646fa58b238df138fe88e05980))
* CalDAV signs in with app passwords only, kept as SHA-256 of their token ([e38b7c7](https://github.com/marank/meanwhile/commit/e38b7c7b2a0ed3f1595d5d3fbc671c47dfd87793))
* let each user choose when their day starts ([f0659a0](https://github.com/marank/meanwhile/commit/f0659a04c60d254fee8ff4f25694733933414f61))
* make the first setup easier for non-technical admins ([149033b](https://github.com/marank/meanwhile/commit/149033b6e32dbd6e85b89c7ae6f41eedaa8535ba))
* offer German with "du" as a language ([cf11859](https://github.com/marank/meanwhile/commit/cf11859d5610f06850ff9ffa16ec4d4645804331))
* start backend and frontend together with just dev ([d0aaffb](https://github.com/marank/meanwhile/commit/d0aaffb22462f5eae106944e45527114d566d381))


### Bug Fixes

* drop daphne and the Docker development stack, close open security alerts ([02a39ba](https://github.com/marank/meanwhile/commit/02a39ba5fc129585d470e0f1c3d17f83dfbba610))
* keep a developer's .env out of the mailer tests ([6dc84a9](https://github.com/marank/meanwhile/commit/6dc84a92802e1b27a9d97b36e6e977b4a7312ec9))
* keep the account's language when signing in on a shared browser ([bd9e540](https://github.com/marank/meanwhile/commit/bd9e5409ea9028cd3877bc1cf2f4654f42169f6a))
* line up the logo and favicon pickers and tell their best size ([17ea181](https://github.com/marank/meanwhile/commit/17ea181be30c7167c52930d6c73300f6e9baa4a1))
* list a calendar's members in the order they were granted ([03c2cd1](https://github.com/marank/meanwhile/commit/03c2cd1d64be39d1ef12e9737195eaeb74c8b48f))
* log in the server's time zone, with the offset to UTC ([cca0903](https://github.com/marank/meanwhile/commit/cca0903ffbf54cd76ccd8857e3dfb6f6dfc617dd))
* mark the API's error messages for translation ([870cce2](https://github.com/marank/meanwhile/commit/870cce264430b7116a2d8c5c31463e8cdc65ae34))
* name the sign-in, prompt, upload, comment and sharing fields for screen readers ([66a7cf0](https://github.com/marank/meanwhile/commit/66a7cf0d0668e8908276d1bd090bb6b3a48242ae))
* say how long the links in invitation and reset emails work ([6558411](https://github.com/marank/meanwhile/commit/65584111ed2ced4cdb498269560922f8f9baac3c))
* send no emails in allauth's own look ([70599f5](https://github.com/marank/meanwhile/commit/70599f5042f793ed7ff07f8e30d1f906354e38e3))
* show the app's own logo and icon while none is uploaded ([ad2ec9b](https://github.com/marank/meanwhile/commit/ad2ec9b06061201fb426575c9178e6f5e4146926))
* smaller rough edges of the setup ([e007216](https://github.com/marank/meanwhile/commit/e00721693205fd50db6e62cafa7c580cf4190884))
* smooth the first setup for non-technical admins ([887093d](https://github.com/marank/meanwhile/commit/887093d62e72f9d0266650b51288cfd9425051c9))
* tidy the container's log output ([370c4a0](https://github.com/marank/meanwhile/commit/370c4a0c84944418e28f91e895f2afa722775586))


### Dependencies

* Bump astral-sh/uv from `a3ea135` to `b22461f` ([#18](https://github.com/marank/meanwhile/issues/18)) ([57c2791](https://github.com/marank/meanwhile/commit/57c2791db738d23bb6266e4dd702731d33469138))
* Bump astral-sh/uv from `d3b601f` to `a3ea135` ([#8](https://github.com/marank/meanwhile/issues/8)) ([23a6fb9](https://github.com/marank/meanwhile/commit/23a6fb949e9757de6faa04c00cb176ac9bc5597f))
* Bump astral-sh/uv from 0.13 to 0.14 ([#30](https://github.com/marank/meanwhile/issues/30)) ([70cb8d7](https://github.com/marank/meanwhile/commit/70cb8d7ac797b6763fbc28bdf2ae18cde3b8bf34))
* Bump axllent/mailpit from v1.33 to v1.34 ([#7](https://github.com/marank/meanwhile/issues/7)) ([6476acd](https://github.com/marank/meanwhile/commit/6476acd0f342e0a826b0f2c63b84eb071ead285c))
* Bump axllent/mailpit from v1.34 to v1.34 ([#23](https://github.com/marank/meanwhile/issues/23)) ([86fd17f](https://github.com/marank/meanwhile/commit/86fd17fd8e61d6e12050b4dc3a02bb5b0476f21f))
* Bump axllent/mailpit from v1.34 to v1.35 ([#43](https://github.com/marank/meanwhile/issues/43)) ([cb72b06](https://github.com/marank/meanwhile/commit/cb72b06f05f6b7bae44e41e99732130716a7c49c))
* Bump cross-spawn from 7.0.6 to 7.1.2 in /frontend ([#22](https://github.com/marank/meanwhile/issues/22)) ([74c4b47](https://github.com/marank/meanwhile/commit/74c4b471beef2950715bea140ab055139535d566))
* Bump django from 6.1.3 to 6.1.4 in /backend ([#28](https://github.com/marank/meanwhile/issues/28)) ([428de4d](https://github.com/marank/meanwhile/commit/428de4d3eba2cf1b574bfc75e9aeabedded3fe09))
* Bump minimatch from 11.0.8 to 11.0.10 in /frontend ([#21](https://github.com/marank/meanwhile/issues/21)) ([400507f](https://github.com/marank/meanwhile/commit/400507f77f24170aa98e55b6d65e86029cca8c6f))
* Bump node from `6bd9ab4` to `5f34ae8` ([#41](https://github.com/marank/meanwhile/issues/41)) ([e2643d4](https://github.com/marank/meanwhile/commit/e2643d4bc67ca634ba079b0082a85a551b1b3a22))
* bump node from 24-alpine to 26-alpine ([#2](https://github.com/marank/meanwhile/issues/2)) ([c40fd02](https://github.com/marank/meanwhile/commit/c40fd021a39bfc042f600f4926504cdff72e004b))
* Bump postcss-selector-parser from 7.1.7 to 7.2.1 in /frontend ([#40](https://github.com/marank/meanwhile/issues/40)) ([9c37940](https://github.com/marank/meanwhile/commit/9c37940f42ee3d8eebfa7929226b2f13a32e3db1))
* Bump postgres from 18-alpine to 18-alpine ([#15](https://github.com/marank/meanwhile/issues/15)) ([77a0728](https://github.com/marank/meanwhile/commit/77a07287cda719a58ccded151df46b45a9acb840))
* Bump postgres from 18-alpine to 18-alpine ([#42](https://github.com/marank/meanwhile/issues/42)) ([ee6f96e](https://github.com/marank/meanwhile/commit/ee6f96e284048fb6a80425386f52e766f523f661))
* Bump python from `65a65fc` to `b70a7fb` ([#32](https://github.com/marank/meanwhile/issues/32)) ([f797b1a](https://github.com/marank/meanwhile/commit/f797b1a6997c710e420f2f441c3b545cd7ae2615))
* bump python from 3.14-slim-trixie to 3.15-slim-trixie ([#1](https://github.com/marank/meanwhile/issues/1)) ([17c2764](https://github.com/marank/meanwhile/commit/17c27646d6a319be3d43876bb8d63de61ee21044))
* Bump redis from 8-alpine to 8-alpine ([#16](https://github.com/marank/meanwhile/issues/16)) ([f519f78](https://github.com/marank/meanwhile/commit/f519f782a522288045803a1c414ea5cb1d9fed8e))
* Bump redis from 8-alpine to 8-alpine ([#29](https://github.com/marank/meanwhile/issues/29)) ([66495c8](https://github.com/marank/meanwhile/commit/66495c8e328925f2322635c1e0cc851cb0debcdc))
* Bump sqlparse from 0.6.0 to 0.6.1 in /backend ([#39](https://github.com/marank/meanwhile/issues/39)) ([7044f5b](https://github.com/marank/meanwhile/commit/7044f5b3423fc0764a7b38d544c8976ac4f40ac2))
* Bump the backend group across 1 directory with 2 updates ([#9](https://github.com/marank/meanwhile/issues/9)) ([ea5908f](https://github.com/marank/meanwhile/commit/ea5908fbe87623515c24e93da63129c24525c694))
* Bump the backend group across 1 directory with 6 updates ([#27](https://github.com/marank/meanwhile/issues/27)) ([28e7cde](https://github.com/marank/meanwhile/commit/28e7cde8b11ecb4c2018380177e3c07ff9999648))
* Bump the frontend group across 1 directory with 16 updates ([#45](https://github.com/marank/meanwhile/issues/45)) ([c252501](https://github.com/marank/meanwhile/commit/c252501667185c55d9293e6c36209810085acfe8))
* Bump the frontend group across 1 directory with 17 updates ([#26](https://github.com/marank/meanwhile/issues/26)) ([b742a57](https://github.com/marank/meanwhile/commit/b742a57af4278772bc73091bf932ef716df319fe))
* Bump the frontend group across 1 directory with 6 updates ([#11](https://github.com/marank/meanwhile/issues/11)) ([560327e](https://github.com/marank/meanwhile/commit/560327ebf2b336b37e64a2e1b25c9d1fa9426a8a))
* Update procrastinate[django] requirement from &gt;=3.11.0 to &gt;=3.12.0 in /backend ([#14](https://github.com/marank/meanwhile/issues/14)) ([45b2eb7](https://github.com/marank/meanwhile/commit/45b2eb7f8611f596787d6333d033ca9b1a7a7e1c))
* Update psycopg[binary] requirement from &gt;=3.3.9 to &gt;=3.3.10 in /backend ([#35](https://github.com/marank/meanwhile/issues/35)) ([383c239](https://github.com/marank/meanwhile/commit/383c239e77fabf9685b5e6d52d2b309644a555c3))
* Update uvicorn[standard] requirement from &gt;=0.54.0 to &gt;=0.56.0 in /backend ([#34](https://github.com/marank/meanwhile/issues/34)) ([9b0979a](https://github.com/marank/meanwhile/commit/9b0979aa89e02bff4ba5dc94d528cbbb6c268641))


### Documentation

* keep the README for users, move development and operations details out ([cff0c32](https://github.com/marank/meanwhile/commit/cff0c32268c44780a7f40140f00aa0fa13465edc))
* rework the comments in compose.yml and .env.example ([6891dca](https://github.com/marank/meanwhile/commit/6891dca2d423e5a57c93c5848bb6dd0ed12820b1))
* show the month, week and list views in the README ([eadd9ff](https://github.com/marank/meanwhile/commit/eadd9ff47a574e899f4fc522d5cf5df55413e5db))
