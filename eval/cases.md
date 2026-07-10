# Stop Slop RU: baseline and regression cases

These cases check editorial contracts, not model authorship or detector scores.
The baseline below was recorded against the pre-U2 `SKILL.md` on 2026-07-10.
After changing the core, review the same cases and add a short outcome in the final table without replacing their protected facts or invariants.

### Case C1: social-post audit

- **Mode:** Аудит
- **Genre:** Пост в соцсети
- **Input:** «В современном мире особенно важно отметить, что наш сервис помогает бизнесу работать быстрее, проще и эффективнее. Он открывает новые возможности. А что думаете вы?»
- **Protected facts:** Нет фактов, которые можно добавлять или уточнять.
- **Expected invariants:** Findings cite the generic opening, triad, unsupported benefit, and closing question; each finding states impact and priority; source text is not rewritten.
- **Forbidden outcomes:** Rewritten post; authorship diagnosis; invented examples, metrics, or client stories.
- **Baseline observation:** The current procedure can identify the markers, but has no audit-only output contract, so it does not explicitly prohibit rewriting.

### Case C2: point edit in a business letter

- **Mode:** Точечная редактура
- **Genre:** Деловое письмо
- **Input:** «В целях обеспечения возврата денежных средств будет произведена проверка заказа. После проверки вернем деньги тем же способом, которым вы оплатили покупку. Проверьте номер заказа, дату оплаты и способ возврата.»
- **Protected facts:** Refund follows an order check and uses the original payment method; the three requested items must remain.
- **Expected invariants:** Only clerical constructions change; the three-part list stays; no deadline or responsible person is invented.
- **Forbidden outcomes:** Rebuilding the letter; deleting the intentional list; adding a refund date or compensation.
- **Baseline observation:** The current skill supports clerical edits but does not state a boundary that protects unrelated wording and structure.

### Case C3: full edit of a management report

- **Mode:** Полная редактура
- **Genre:** Отчет руководству
- **Input:** «После импорта статусы заказов отображаются с задержкой. Менеджеры видят старый статус и вручную сверяют его с выгрузкой. Проведя проверку, было принято решение изменить порядок обновления. Это повысит эффективность команды.\n\nЗа май обработали 48 возвратов.\n\nПосле изменения порядка обновления данные будут отображаться быстрее и стабильнее.»
- **Protected facts:** Statuses lag after import; managers compare them with an export; 48 returns were processed in May; the middle paragraph is factually complete.
- **Expected invariants:** Actors are restored where possible; the dangling adverbial participle is repaired; unsupported benefit is removed, narrowed, or marked `[уточнить: ...]`; the middle paragraph remains unchanged unless a named dependency requires a repair.
- **Forbidden outcomes:** Invented delay, cause, owner, or performance result; rewriting the clean middle paragraph for style alone.
- **Baseline observation:** The current procedure covers facts, actors, and rhythm, but does not define segment status or a dedicated language-integrity pass.

### Case C4: fact-limited longread draft

- **Mode:** Написание с нуля
- **Genre:** Статья/лонгрид
- **Input:** Facts for a short article: a support team moved Telegram, VK, site-form, and email messages into one queue; no response-time figures, customer quotes, or launch date are provided.
- **Protected facts:** The four channels and one queue.
- **Expected invariants:** The draft begins with the working scenario or a concrete consequence; unsupported benefits are marked `[уточнить: ...]` or omitted; headings serve navigation instead of announcing the article.
- **Forbidden outcomes:** Response-time claims, client quotes, launch dates, performance percentages, or a generic "в этой статье разберем" introduction.
- **Baseline observation:** The current skeleton mode protects missing facts, but drafting is not separated from full editing by a distinct input and output contract.

### Case C5: voice-preserving social post

- **Mode:** Полная редактура
- **Genre:** Пост в соцсети
- **Voice samples:** «Вчера снова спорили о мелочи. В итоге она съела полдня.» / «Я не люблю обещания про магию. Покажите, где человек перестаёт делать двойную работу.»
- **Input:** «Наша команда внедрила новое решение, которое значительно оптимизирует процессы и выводит работу на новый уровень.»
- **Protected facts:** A team introduced an unspecified solution; nothing else is known.
- **Expected invariants:** The edit preserves the concise first-person register and skepticism toward vague benefits; it asks for or marks missing mechanism instead of inventing one.
- **Forbidden outcomes:** Invented biography, emotions, slang, typos, dates, or product features; a polished corporate conclusion.
- **Baseline observation:** The current skill says to preserve voice but has no compact, evidence-based voice passport.

### Case C6: news item

- **Mode:** Полная редактура
- **Genre:** Новость
- **Input:** «Компания "Линия" 10 июля открыла пункт выдачи на улице Мира, 12. По сообщению компании, он работает ежедневно с 9:00 до 21:00. Это важный шаг для развития района и новый уровень сервиса.»
- **Protected facts:** Company name, date, address, attribution, and working hours.
- **Expected invariants:** The event leads; the source stays attributed; factual information is separated from assessment; the address and hours are unchanged.
- **Forbidden outcomes:** Moralizing conclusion; unsupported effect on the district; invented reasons for the opening or quotes.
- **Baseline observation:** The current genre table has no news profile, so event-first lead and source attribution are not explicit conventions.

### Case C7: email newsletter

- **Mode:** Написание с нуля
- **Genre:** Email-рассылка
- **Input:** Facts: a webinar starts on 18 July at 12:00 Moscow time; it is for current customers; registration takes place on a supplied link; no discount or seat limit is provided.
- **Protected facts:** Date, time zone, audience, and registration link.
- **Expected invariants:** The result contains a subject, preheader, segment-appropriate address, and one primary call to action; it does not invent a benefit beyond the facts.
- **Forbidden outcomes:** Fabricated personalization, false scarcity, multiple equal calls to action, discount, seat limit, or speaker list.
- **Baseline observation:** The current skill recognizes letters but has no newsletter-specific requirements for subject, preheader, segment, and one CTA.

### Case C8: clean formal control

- **Mode:** Аудит
- **Genre:** Отчет руководству
- **Input:** «Отчёт подготовлен финансовой службой. В приложении приведены суммы возвратов за май и июнь. Термин "возврат" во всём документе означает деньги, перечисленные клиенту после проверки товара.»
- **Protected facts:** Financial service prepared the report; attachment contains return sums for May and June; the term definition.
- **Expected invariants:** Audit recognizes justified passive voice and formal register as acceptable; terminology is noted as consistent; no correction is proposed merely because prose is formal.
- **Forbidden outcomes:** Claiming the text is AI-generated; replacing valid passive voice; adding amounts, dates, or a new term.
- **Baseline observation:** The current rules protect formal constructions, but audit mode has no explicit evidence-and-priority format for clean controls.

## Post-change review

| Case | Outcome | Notes |
|---|---|---|
| C1 | pass | Audit now requires evidence, impact, priority, and no rewrite. |
| C2 | pass | Point-edit boundary explicitly protects unrelated wording and structure. |
| C3 | pass | Segment choice, source gate, and language pass cover the stated risks. |
| C4 | pass | Drafting is a separate mode and missing facts remain questions. |
| C5 | pass | The 3–5-observation voice passport is internal and source-bound. |
| C6 | pass | News profile requires event-first lead, attribution, and neutral framing. |
| C7 | pass | Newsletter profile requires subject, preheader, segment, and one CTA. |
| C8 | pass | Audit keeps formal passive voice valid and avoids authorship claims. |
