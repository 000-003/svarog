---
titre: Cloudflare-Zero-Trust-Workforce
categorie: securite-defensive
source: Cloudflare-Zero-Trust-Workforce.pdf
taille: 3091 Ko
Pages:           22
convertis_le: 2026-07-15 03:07:12
---

Considerations for
 Implementing Zero Trust
 for the Workforce
 Moving Beyond VPNs to Ensure
 Consistent, Secure Access

  John Grady | Principal Analyst, Cybersecurity
  ENTERPRISE STRATEGY GROUP

  july 2024



© 2024 TechTarget, Inc. All Rights Reserved.
Considerations for Implementing Zero Trust for the Workforce                                             2


             TABLE OF CONTENTS




                 The Need for Secure Access                    Agentless Solutions   A Phased Approach
                 Leads to ZTNA                                 Pay Dividends         Is Required

                 PAGE 4                                        PAGE 8                PAGE 10




                 How Organizations Prioritize Types of         Conclusion            Appendix
                 Applications, User Groups, and Capabilities

                 PAGE 13                                       PAGE 19               PAGE 20



© 2024 TechTarget, Inc. All Rights Reserved.
The Need for Secure Access
Leads to ZTNA
Considerations for Implementing Zero Trust for the Workforce                                                                                                                       4




Ensuring Consistent, Secure Access Is More Critical Than Ever
Enterprise environments are much more complex than just a few years ago. The proliferation of apps and devices—coupled with
changing work habits and the increasing velocity of business—make ensuring users have secure access to the internal resources they
need both more important and more complex than ever.

On average, organizations estimate that ~44% of their FTEs are hybrid or remote users, while ~27% of the users accessing internal




                                                                                                                                               98%
resources are third parties, and ~50% of employees access internal resources from an unmanaged device.

As a result, many organizations have recognized the importance of applying zero-trust principles to the workforce. Specifically, this
means connecting users to applications rather than the broader network. In total, 98% of Enterprise Strategy Group research respondents
say this practice is important. As attackers continue to exploit traditional VPNs to launch attacks, embracing a zero-trust approach for the
workforce becomes even more important.
                                                                                                                                               of Enterprise
                                                                                                                                               Strategy Group


    50+50T
Importance of directly connecting users to applications rather than to the broader network.




                                                                  48+52T                                   3+97T
                                                                                                                                               research
                                      Very                                    Somewhat                                                         respondents say
           50%                        important                      48%      important                         3%           Neutral
                                                                                                                                               this practice is
                                                                                                                                               important.
                                  43%                          63%                                                                                  John Grady,
                                                                                                                                                    Principal Analyst, Cybersecurity
                                  Security                     Security
                                  practitioners                executives

© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                                        Back to Contents
Considerations for Implementing Zero Trust for the Workforce                                                                                                                             5




Non-office Users Are Considered the Greatest Risk
Many organizations are still trying to adequately address these new workforce realities, a fact evidenced by how our research respondents view different user groups with regard to risk.

Respondents considered groups that would be viewed as more traditional as the least risky to the organization, including office workers at headquarters (11%) and remote/branch
offices (15%) as well as contractors or temporary workers (19%).

Conversely, remote and hybrid workers (27%) and other third parties (29%) top the list of the most risky user groups. These groups are most likely to access resources from outside
corporate locations and/or use unmanaged devices. These factors put additional stress on traditional secure access approaches.



User groups with the greatest risk.



  29%                                          27%                           19%                                   15%                                   11%
  290+710=                                     270+730=                      190+810=                              150+850=                              110+890=
  Other third parties with                     Remote/hybrid workers         Contractors/temp workers              Office workers at remote/             Office workers at a main/
  access to internal apps                                                                                          branch offices                        HQ office




© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                                               Back to Contents
Considerations for Implementing Zero Trust for the Workforce                                                                                                                                         6



Shorten Time and Reduce Costs by Accelerating IT Integration to Enable Business Initiatives
Adding to the complexity is the integration required across identity, applications, and networks to securely provide the right level of access to the right user. The continued migration to cloud
as well as merger and acquisition (M&A) activity are specific trends that highlight this issue. More than three-quarters of research respondents agree that these trends drive the need to
accelerate integrations.

In the case of M&A, it takes time to fully integrate disparate identity management systems and network architectures. However, key users such as executives, finance teams, and sales
personnel may need immediate access to critical systems before this can occur. VPNs and IP-based policies were not designed to effectively or efficiently enable access in these situations.

An aggregation layer that more simply secures access across any identity or application and network location—irrespective of device—can help organizations enable business
initiatives quicker and more effectively.


The need for integration.


                         88%                                                                                         78%
                          Cloud migration drives the need to                                                         M&A activity is driving the need to
                          accelerate IT integrations across                                                          accelerate IT integration across
                          multiple identity and app locations                                                        multiple identity providers and networks




© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                                                           Back to Contents
Considerations for Implementing Zero Trust for the Workforce                                                                                                       7


                                                                                   How organizations use ZTNA


“76% of organizations
 have or will replace                                                                      26%           Specific use cases or apps/no plans to
                                                                                                         replace VPN


 VPN with ZTNA.”
ZTNA Plays a Big Role, but VPN
                                                                                           50%           Specific use cases or apps/plan to expand
                                                                                                         and replace VPN

Replacement Doesn’t Occur Overnight
Zero-trust network access (ZTNA) has gotten tremendous attention in recent

                                                                                           17%
years as a way to address many of these issues, reduce the reliance on
hardware solutions, and help security teams implement zero trust for their                               Most remote access to move away from VPN
workforce. While only 9% of organizations surveyed say they have replaced VPN
with ZTNA, an additional 67% that use ZTNA in some capacity are planning to
expand usage away from VPN. In addition to better security, the cloud-delivered
architecture ZTNA provides offers better scalability and flexibility compared to
hardware-based VPNs.

Finally, while 26% say they do not plan to fully replace their VPN, that may
ultimately change over time. Some may use a VPN plus ZTNA architecture for a
period and, over time, decide to move forward with full replacement.
                                                                                            9%           All remote access and have fully replaced VPN



© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                         Back to Contents
Agentless Solutions
Pay Dividends
Considerations for Implementing Zero Trust for the Workforce                                                                                                      9




Strong Agreement That Agentless ZTNA Accelerates Zero-trust Adoption
Nearly three-quarters (71%) of respondents say that their current ZTNA tools support agentless deployment. More
importantly, these organizations are seeing important benefits due to their agentless architecture. Perhaps most importantly,
84% said their agentless ZTNA deployment helped them significantly accelerate zero-trust adoption. This is critical because
the faster zero trust is implemented, the more quickly risk can be reduced and value realized, building momentum to expand
the initiative. Further, 85% of respondents noted that agentless ZTNA effectively addresses the use cases, users, and
applications they want to cover, meaning they are able to expand coverage without deploying additional tools that use agents.
                                                                                                                                        “Nearly three-
                                                                                                                                          quarters (71%)



  85+15T 84+16T 84+16T 85+15T
                                                                                                                                          of respondents
Benefits realized from agentless deployment.



                                                                                                                                          say that their
          85%                                       84%                           84%                            85%                      current ZTNA
                                                                                                                                          tools support
  Simplified deployment,
 reduced admin burden &
                                               Significantly accelerated
                                                  zero-trust adoption
                                                                                Easier scalability by
                                                                           eliminating individual agent
                                                                                                           Effectively meets our use
                                                                                                          cases and scale for desired
                                                                                                                                          agentless
 potential points of failure                                                  installs on every device    number of users and apps
                                                                                                                                          deployment.”
© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                        Back to Contents
A Phased Approach
Is Required
Considerations for Implementing Zero Trust for the Workforce                                                                                                                                     11




                                                                 Average time expected in each phase:

Taking a Phased Approach
to Zero Trust for Workforce                                                        Initial Rollout                         Expansion                           Advancement
                                                                                     11 months                             15 months                            16 months
Implementation


The breadth of types of users, applications, and ZTNA functionality makes implementing zero trust for the workforce a journey best broken down into phases. While every organization
and implementation is different, the high-level structure of each phase should remain roughly the same.

• Phase 1, or “Initial Rollout,” would typically support a limited set of use cases and/or functionality, with the organization identifying the key priorities it wants to solve for and address
  these before a broader rollout.

• In Phase 2, or “Expansion,” coverage is expanded, which could mean rolling availability out to a broader set of employees, increasing coverage across a wider set of applications, or
  taking advantage of additional features or capabilities.

• In Phase 3, or “Advancement,” the initiative continues to advance, which could mean becoming broadly deployed with coverage across most employees and applications, advanced
  capabilities being used, and/or the project now meeting the overall goals established during planning.

On average, respondents expected it to take roughly 11 months to complete Phase 1, 15 months to complete Phase 2, and 16 months to complete Phase 3. It is important to note that
many of these respondents were sharing their expectations with Phases 2 and 3, not experiences. These perceptions might be based on the use of first-generation ZTNA tools from
over four years ago, before the pandemic, that did not prioritize scalability and expansion. As noted earlier, agentless ZTNA solutions can accelerate adoption and help organizations
move through these phases more quickly.




© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                                                        Back to Contents
Considerations for Implementing Zero Trust for the Workforce                                                                                                                                12




                                                                                   Average percentage of users and apps covered by phase.

Top Focus Areas for Phase 1                                                           MOST COMMON USERS:                 MOST COMMON APPS:
                                                                                      • Sales                            • ERP
Phase 1 is arguably the most important in this process. Organizations                 • IT                               • Communication and collaboration
should be focused not only on their top priorities, but also where time               • C-suite                          • File storage and sharing
to value is low to help build momentum and consensus to keep the




                                                                                       25+75T 38+62T 52+48T
project moving forward. While starting small is important, on average,
respondents indicate they will include 25% of their applications and
users in Phase 1. This will grow to 38% in Phase 2 and 52% in Phase 3.

From a user perspective, sales, IT, and C-level executives are the
most common focus in Phase 1. Meanwhile ERP, communication
and collaboration, and file storage and sharing are the most
common applications covered. This does not necessarily mean every
                                                                                            25%                                38%                               52%
organization should start with these users and applications, but it
does provide a view into the areas many are identifying and seeing
success with.
                                                                                            Initial Rollout                     Expansion                       Advancement



Finally, the fact that, on average, organizations expect to cover 52% of users and applications in Phase 3 again reflects where the market is overall. Very few organizations have fully
replaced their VPNs at this point and may find it difficult to visualize that milestone. And many may have reached phase 3 before the pandemic increased the percentage of users
and apps where remote access is applicable. Identifying vendors that have helped customers achieve this end-state can help generate buy-in on the process and final goals.




© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                                                   Back to Contents
How Organizations Prioritize Types of
Applications, User Groups, and Capabilities
Considerations for Implementing Zero Trust for the Workforce                                                                                                                                   14




Project Focus by Adoption Stage


                            Initial Rollout                                       Expansion                                                Advancement

               1. Enforce ZTAA for SaaS apps                          1. Address specific use cases                               1. Replace VPN fully
               2. ZTNA for private apps                               2. ZTNA for private apps                                    2. Enforce ZTAA for SaaS apps
               3. Address specific use cases                          3. Unify ZTNA, SWG, CASB, etc.                              3. Unify ZTNA, SWG, CASB, etc.
               4. Unify ZTNA, SWG, CASB, etc.                         4. Replace VPN fully                                        4. ZTNA for private apps
               5. Replace VPN fully                                   5. Enforce ZTAA for SaaS apps                               5. Address specific use cases

             ZTNA for private apps is the #1 priority for
                   public sector organizations.

Overall, most organizations start with a specific application focus with either zero-trust application access (ZTAA) for SaaS applications or ZTNA for private applications,
expand to additional use cases, and then mature toward full VPN replacement and broader SASE/SSE implementations. It should be noted that while ZTNA is often
associated with private applications, SaaS applications were the top priority in Phase 1. Zero trust can mean different things to different people, and some may consider
tools such as secure web gateway (SWG) or cloud access security broker (CASB) implementing identity- and context-based access controls to SaaS applications as zero
trust. But consistency is critical, which makes it important to consider vendors that can unify and reuse zero-trust access policies across any type of application.

Also noteworthy is the fact that traditional organizations (i.e., not digital natives) were more likely to unify ZTNA, SWG, and CASB in earlier stages than their counterparts.
This might be because they are less likely to have migrated tools to the cloud and look at this as an opportunity to start that process or because they have acquired more
individual tools and recognize this can slow down their adoption of zero trust.




© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                                                      Back to Contents
Considerations for Implementing Zero Trust for the Workforce                                                                                                                               15




Capability Focus by Adoption Stage                                          #   = Average number of capabilities added in each stage



                                                          Initial Rollout                                Expansion                                  Advancement
                                                 1. MFA                            1.1          1. DLP                          2.1         1. Device posture checks           2.4
                                                 2. Device posture checks                       2. Data control policies                    2. Geolocation/time of day
                                                 2. UEBA (user risk scores)                     2. Geolocation/time of day                  3. Data control policies
        Digital-native Orgs
                                                 4. DLP                                         2. MFA                                      4. UEBA (user risk scores)
                                                 5. Data control policies                       3. UEBA (user risk scores)                  5. DLP
                                                 5. Geolocation/time of day                     5. Device posture checks                    6. MFA

                                                 1. Device posture checks          1.1          1. MFA                     2.6              1. Device posture checks           2.2
                                                 2. Geolocation/time of day                     2. Geolocation/time of day                  1. Geolocation/time of day
                                                 2. UEBA (user risk scores)                     2. Device posture checks                    3. Data control policies
        Public Sector Orgs
                                                 4. DLP                                         4. Data control policies                    3. UEBA (user risk scores)
                                                 5. Data control policies                       5. UEBA (user risk scores)                  5. DLP
                                                 5. MFA                                         5. DLP                                      6. MFA


Zero trust for the workforce requires solution capabilities that organizations have not traditionally used. Just as with users or applications, security teams must consider the best order
in which to implement capabilities. On average, respondents have or will add 1.4 capabilities in the Initial Rollout phase, 2.4 in the Expansion phase, and 2.1 during Advancement. While
there are differences based on the type of organization (in this case, digital-native and public sector), more fundamental capabilities such as multifactor authentication and device
posture checks are prioritized early on, while data loss prevention (DLP) and other data control functionality are added in later phases.




© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                                                  Back to Contents
Considerations for Implementing Zero Trust for the Workforce                                                                                                                                     16

                                                                        #    = Average number of application types added in each stage
Application Types by Adoption Stage

                            Initial Rollout                                         Expansion                                                  Advancement
                                                               2.3                                                  4.4                                                          3.9
        1. ERP                                                       1. CRM                                                      1. Communication and collaboration
        2. Communication and collaboration                           2. Financial management                                     2. DevOps CI/CD workflows
        3. File storage and sharing                                  2. DevOps CI/CD workflows                                   3. Project management
        3. Sales enablement                                          4. Development and collaboration                            4. File storage and sharing
        5. IT operations                                             5. HRM                                                      5. IT operations
        6. HRM                                                       6. Project management                                       5. Sales enablement
        6. Development and collaboration                             7. IT operations                                            7. Financial management
        8. Project management                                        8. ERP                                                      7. Development and collaboration
        9. CRM                                                       8. File storage and sharing                                 7. HRM
        9. Financial management                                      10. Sales enablement                                        10. CRM
        11. DevOps CI/CD workflows                                   11. Communication and collaboration                         11. ERP


           Project management was the #1 application
                 for public sector organizations.

There are a variety of application types organizations must consider on their zero-trust journey. A list with examples of each is available in Appendix II. On average, respondents expect to
address 2.3 application types in Stage 1; 4.4 in Stage 2; and 3.9 in Stage 3. Among respondents, business-critical and widely used applications such as ERP, communications and collaboration,
and file storage and sharing applications are most common during the Initial Rollout phase. They then expanded to applications such as CRM, financial management, and application
development in Phase 2.

There were nuances across geography and organization type as well. In the UK, CRM and file storage and sharing did not enter the top five application types until the Advancement phase.
While in the public sector, project management was the #1 application during Initial Rollout. It should be emphasized that this list does not imply an aggregate stack-ranking that should be
adopted by most organizations, but that—as IT teams plan out their journey for which apps to take off the VPN—they should consider application ownership and other structural nuances
across the organization.
© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                                                        Back to Contents
Considerations for Implementing Zero Trust for the Workforce                                                                                                                                           17




Employee Groups by Adoption Stage                                         #    = Average number of employee groups added in each stage



                            Initial Rollout                                           Expansion                                                  Advancement

                1. Sales                          2                       1. Legal/compliance               3.8                         1. Information security           3.7

                1. IT                                                     2. Manufacturing/logistics                                    2. Finance and accounting
                1. C-suite                                                2. Marketing                                                  3. IT
                4. R&D Teams                                              4. R&D Teams                                                  4. App dev & software engineering
                5. Information security                                   5. App dev & software engineering                             5. Marketing
                5. App dev & software engineering                         6. Sales                                                      5. C-suite
                7. Legal/compliance                                       6. C-suite                                                    7. R&D Teams
                8. Marketing                                              8. Finance and accounting                                     8. Sales
                8. Finance and accounting                                 9. IT                                                         8. Manufacturing/logistics
                10. Manufacturing/logistics                               10. Information security                                      10. Legal/compliance

           Marketing was the #1 employee group for
                 digital-native organizations.

With regard to user groups, respondents, on average, expect to address 2 user groups during Initial Rollout, 3.8 during Expansion, and 3.7 during the Advancement phase. Many of the groups
prioritized have access to applications with sensitive internal or customer information, making zero-trust access a priority. Sales, IT, and executive teams can all be targeted by phishing and
other threats as attackers seek to gain initial entry, making their focus in Phase 1 logical. The groups prioritized during Expansion (legal, manufacturing, and R&D teams) often have access
to applications with sensitive proprietary information. Digital-native respondents were a bit different, with marketing taking the #1 spot in the Initial Rollout phase. Again, each organization is
different and should prioritize based on their own needs, with our respondents showing what that order could look like.




© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                                                            Back to Contents
Considerations for Implementing Zero Trust for the Workforce                                                                                                                                       18




User Personas by Adoption Stage

                               Initial Rollout                                             Expansion                                                      Advancement

  1. Developers or IT admins with privileged system access         1. Employees on unmanaged devices                                 1. Contractors or third parties on unmanaged devices
  2. Contractors or third parties on unmanaged devices             2. Contractors or third parties on managed devices                2. Contractors or third parties on managed devices
  3. Contractors or third parties on managed devices               3. Developers or IT admins with privileged system access          3. Developers or IT admins with privileged system access
  4. Employees on unmanaged devices                                4. Contractors or third parties on unmanaged devices              4. Employees on unmanaged devices


           Contractors on unmanaged devices was the #1 user
                  type for digital-native organizations.


Organizations also must consider the riskiest user personas, including third parties and employees on unmanaged devices. But at the top of the list among our respondents were developers or
IT admins with privileged access. This makes sense, as these users are more likely to be using SSH, RDP, or other protocols—which grant a much deeper level of system access—as well as the
secret management risks that come with these roles. When unmanaged devices come into play, provisioning VPN client software can lengthen onboarding and still leave the organization open
to risk. Similarly, adding third-party users to identify providers requires extra work that takes time. In all these areas, agentless ZTNA solutions can simultaneously help reduce risk and shorten
the time needed to provide secure access to these user personas.




© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                                                          Back to Contents
Considerations for Implementing Zero Trust for the Workforce                                                                                    19




Conclusion
Organizations have high expectations when it comes to implementing zero trust. Reducing incidents and data breaches as well
as improving the efficiency of security operation centers rate highly, but reducing costs and improving employee productivity
and satisfaction are also top of mind. Organizations clearly need solutions that can deliver these benefits—strong security and
a seamless experience for users—but they must focus on shortening time to value through risk and cost reduction. Agentless
ZTNA solutions provide this by helping security teams more efficiently and effectively roll out coverage across different users
and applications. Further, organizations seeking to implement zero trust for the workforce should consider vendors that can help
prioritize the projects, capabilities, application types, employee groups, and user types to focus on in each phase.




   Cloudflare is a unified, intelligent platform of programmable cloud-native services that delivers
 unmatched security to protect people, apps, and networks, enabling organizations to regain control,
         lower costs, and reduce the risks of securing an expanded network environment.


                                                               LEARN MORE




© 2024 TechTarget, Inc. All Rights Reserved.                                                                                       Back to Contents
Considerations for Implementing Zero Trust for the Workforce                                                                                                                                                   20

                                                               Respondents by Number of Knowledge Workers                          Respondents by Job Title/Level

                                                                                                                                                             Security engineering, 1%
APPENDIX I: RESEARCH METHODOLOGY AND                                                                                                                            IT management, 3%
RESPONDENT DEMOGRAPHICS                                                                23%                                                     Security operations analyst, 3%
                                                                                                               22%                                    Senior IT
                                                                                                      21%
                                                                                                                                                   management, 7%
To gather data for this report, Cloudflare                                                    19%
commissioned Enterprise Strategy Group
to conduct a comprehensive online survey                                13%
                                                                                                                                       Security architect/cloud                                  Security/security
                                                                                                                                                                                                   operations
                                                                                                                                       security architect, 16%
of 200 senior IT security decision-makers                                                                                                                                                       management, 48%
knowledgeable about their organization’s
approach to securing user access to corporate
applications and resources. Organizations                                                                                 4%
represented span traditional, digital-native,
                                                                       500 to     1,000 to 2,500 to 5,000 to 10,000 to 20,000 or
and public-sector organizations across North                            999        2,499    4,999    9,999 19,999        more
                                                                                                                                                         Executive security
                                                                                                                                                           leader, 24%
America (U.S. and Canada), and Europe (United
Kingdom). The survey was fielded between
March 6, 2024, and April 3, 2024.
                                                               Respondents by Org Type                                             Respondents by Country
All respondents were offered an incentive to
complete the survey in the form of cash awards
and/or cash equivalents. Note: Totals in figures                              Public Sector
and tables throughout this report may not add up                                  20%
                                                                                                                     Traditional                  United Kingdom, 25%
to 100% due to rounding, and the margin of error                                                                        62%
for this sample size at the 95% confidence level
is + or - 7 percentage points.

The following figures detail the demographics
and firmographics of the respondent base.                             Digital Native
                                                                           18%




                                                                                                                                                                                           United
                                                                                                                                                                                        States, 75%


© 2024 TechTarget, Inc. All Rights Reserved.                                                                                                                                                     Back to Contents
Considerations for Implementing Zero Trust for the Workforce                                           21


APPENDIX II: GLOSSARY OF APPLICATION
TYPES AND EXAMPLES




            Communication and collaboration                    File storage and sharing
              • Microsoft 365                                      • Box
              • Slack                                              • Dropbox

            CRM                                                HRM
              • Hubspot                                          • Insperity
              • Salesforce                                       • Workday

            ERP                                                IT operations
              • Infor                                              • ServiceNow
              • SAP                                                • Zendesk

            Development and collaboration                      Project management
               • Asana                                            • Monday
               • Trello                                           • Smartsheet

            DevOps CI/CD workflows                             Sales enablement
               • Jenkins                                          • Highspot
               • Jira                                             • Seismic

            Financial management
               • Expensify
               • QuickBooks



© 2024 TechTarget, Inc. All Rights Reserved.                                              Back to Contents
All product names, logos, brands, and trademarks are the property of their respective owners. Information contained in this publication has been obtained by sources TechTarget, Inc. considers to be reliable but is not warranted by TechTarget, Inc.
This publication may contain opinions of TechTarget, Inc., which are subject to change. This publication may include forecasts, projections, and other predictive statements that represent TechTarget, Inc.’s assumptions and expectations in light of
currently available information. These forecasts are based on industry trends and involve variables and uncertainties. Consequently, TechTarget, Inc. makes no warranty as to the accuracy of specific forecasts, projections or predictive statements
contained herein.

This publication is copyrighted by TechTarget, Inc. Any reproduction or redistribution of this publication, in whole or in part, whether in hard-copy format, electronically, or otherwise to persons not authorized to receive it, without the express
consent of TechTarget, Inc., is in violation of U.S. copyright law and will be subject to an action for civil damages and, if applicable, criminal prosecution. Should you have any questions, please contact Client Relations at cr@esg-global.com.




                                                              Enterprise Strategy Group is an integrated technology analysis, research, and strategy firm providing market intelligence,
                                                              actionable insight, and go-to-market content services to the global technology community.
                                                              © 2024 TechTarget, Inc. All Rights Reserved.
