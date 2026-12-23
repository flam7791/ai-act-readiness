# Screening guide: how to answer each question

For the owner of a use case. Answer for what the system is used for, not for the technology in it.
If a question cannot be answered, leave it out: the tool then proposes no category, which is safer
than a guess.

> The boundaries below follow two Commission texts, read on 23 December 2026: the guidelines on
> prohibited practices (text of 4 February 2025) and the **draft** guidelines on high-risk
> classification (19 May 2026; the final text was announced for the end of 2026). Neither binds a
> court, the second can still change, and none of this is legal advice.

## 1. Your role: `role`

| Answer | When |
|---|---|
| `deployer` | you use a system someone else built |
| `provider` | you built it, or had it built under your name, and others use it |
| `provider_and_deployer` | you built it and use it yourselves |

## 2. Is it a practice the Act bans? `prohibited_practice`

`null` means "none of these". Codes are in the [legal basis](legal-basis.md#screening-codes).

| Ask | Yes, if | No, if |
|---|---|---|
| Does it exploit people who are vulnerable? `exploiting_vulnerabilities` | it aims at age, disability or money trouble and is likely to cause them serious harm | it uses age or income to protect or help them, within the law |
| Does it manipulate or deceive? `manipulative_techniques` | hidden or deceptive techniques push people into a seriously harmful choice | it is ordinary, visible persuasion |
| Does it score people on behaviour or personality? `social_scoring` | the data comes from an unrelated part of their life, or the treatment is out of proportion, and they are worse off for it. This applies to private companies too, and to prices and refusals | the data is relevant to the decision, lawful, and the effect is proportionate |
| Does it predict crime? `crime_prediction_by_profiling` | it predicts that a person will offend from their profile or personality alone | it looks at transactions or facts, as anti-money-laundering checks required by law do |
| Does it collect faces? `untargeted_facial_scraping` | it gathers face images in bulk from the internet or cameras for a recognition database | it searches for one given person |
| Does it sort people by body data? `biometric_categorisation_sensitive` | it infers race, politics, union membership, religion, sex life or orientation | it infers something else (see question 4) |
| Does it recognise faces live in public, for the police? `realtime_remote_biometric_identification_public` | live recognition of people in public spaces for law enforcement | recordings, or a private operator (see question 4) |
| Does it make intimate material? `non_consensual_intimate_material`, `child_sexual_abuse_material` | it produces, or can foreseeably be used to produce, intimate images of a real person without consent, or any sexual material of children | none of this, and safeguards are in place; ask counsel if you are not sure they are enough |

Emotion recognition at work or in education is banned too. Answer it in question 3 only; the tool
draws the conclusion (`emotion_recognition_workplace_or_education` is the code it reports).

## 3. Does it read emotions? `emotion_recognition`

Emotion recognition means inferring an emotion or intention **from the body**: face, voice, posture, pulse, typing rhythm.

| Answer | When |
|---|---|
| `workplace` | the people read are staff **or applicants**, from recruitment and probation onwards. Banned. Looking for stress, burnout or depression at work is not covered by the medical exception |
| `education` | the people read are pupils, students or candidates for admission. Banned |
| `other` | anyone else, such as customers or callers. High-risk; the tool sets the area itself (`1c_emotion_recognition`), so leave question 4 `null` |
| `none` | it reads **written text** (what people say, not how their body says it); it detects a **physical state** such as fatigue or pain; or it only notes a visible expression without concluding what the person feels |

## 4. Is it used in one of the areas the Act lists? `annex_iii_area`

Take it in two steps, because the difference decides whether duties apply.

1. **Is the system used in the process the area names?** If it is not part of that process, answer `null`.
2. **If it is, but only helps with a side task, give the area and a ground in question 5.** Do not
   answer `null`: a helper inside a listed process still needs a written assessment and
   registration by its provider, so ask your supplier for it. If you hesitate between the two, give the area and the ground, and counsel will look at it.

| Area | Inside | Not part of it: `null` |
|---|---|---|
| `1_biometrics` | recognising people at a distance against a database without them taking part; inferring sensitive or protected characteristics, including health, from the body | confirming that someone is who they claim to be; access or login where enrolled people take part knowingly; estimating age or another trait that is not sensitive; seeing objects, clothes or the mere presence of people |
| `2_critical_infrastructure` | a safety function in traffic, water, gas, heating, electricity or critical digital infrastructure, where the operator is a designated critical entity | forecasting, optimisation, planning, cybersecurity only |
| `3_education` | admission, marks that count, the level someone is placed at, watching for cheating during a test | learning aids with no mark or certificate; checks outside the test |
| `4a_recruitment_selection` | finding, targeting, filtering, scoring or ranking applicants, and any step of handling a vacancy or its applications | the company's image; tools only the applicant uses; help for people already hired |
| `4b_work_decisions_monitoring` | pay, promotion, dismissal, tasks given on behaviour or traits, monitoring or evaluating performance, and any step of preparing those decisions | booking rooms or travel; optional tips; safety alarms that do not evaluate the worker |
| `5a_public_benefits` | a public authority, or someone acting for it, deciding or preparing whether a person gets, keeps or loses a benefit or service | sending a file to the right desk; claims made by companies |
| `5b_creditworthiness` | judging whether a **person** can repay, also when the score is sold to others | companies assessed on company data; fraud and forged documents; valuing the collateral; marketing groups; pricing studies; following loans already granted; complaints and customer questions |
| `5c_life_health_insurance_pricing` | risk assessment or pricing of **life or health** cover for people, also for groups of insured people | other insurance; checking and paying claims; designing products from aggregated data |
| `5d_emergency_dispatch` | sorting emergency calls or patients by urgency, or sending help | tools not used on live emergencies |

## 5. Does it only do a side task? `derogation_ground`

Fill this only with an area from question 4. The tool never accepts the claim: it sends it to counsel.

| Ground | The system |
|---|---|
| `narrow_procedural_task` | does one defined, mechanical step: schedules, files, converts, checks a fact yes or no, writes up what a person specified |
| `improves_completed_human_activity` | polishes or checks work a person has already finished, without changing the judgement |
| `detects_patterns_without_replacing_review` | looks back at past decisions for patterns, and influences no open case |
| `preparatory_task` | gathers or organises material for a person, and evaluates nobody |

It is **not** a side task if the system scores, ranks or recommends something about a person, even
when a human decides afterwards. It never applies when the answer to question 6 is `true`.

## 6. Yes or no

| Question | `true` when |
|---|---|
| `profiling` | it uses personal data to judge or predict something about a person: performance, finances, health, behaviour, interests, reliability. Sorting by a known fact such as age is not profiling |
| `interacts_with_people` | people talk or write to it directly, staff included |
| `generates_synthetic_content` | it creates text, images, audio or video. Correcting spelling or format does not count |
| `deepfake_published` | it publishes realistic fake images, audio or video, or text on public matters that nobody reviewed |
| `public_service_deployer` (optional) | you are a public body, or a private company providing a public service |
