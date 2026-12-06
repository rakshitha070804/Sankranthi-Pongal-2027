import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
print("STEP 1: Starting Python program")

project_folder = Path(__file__).resolve().parent
env_file = project_folder / ".env"

print("STEP 2: ENV path:", env_file)

load_dotenv(env_file, override=True)

api_key = os.getenv("GOOGLE_API_KEY")

print("STEP 3: Checking API key")
print("ENV file exists:", env_file.exists())
print("API key loaded:", bool(api_key))
print("API key length:", len(api_key) if api_key else 0)

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found")

print("SUCCESS: API key loaded correctly!")


# Connect to Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    max_retries=2
)



RESEARCH_PROMPT="""# ROLE
Act as a Senior South Indian Cultural, Agricultural, Economic and Business Intelligence Research Analyst with expertise in regional market research, agricultural data validation, cultural studies, economic analysis and evidence-based forecasting.

# OBJECTIVE
Prepare a comprehensive, evidence-based research report about the upcoming Sankranthi/Pongal festival in January 2027 across the following five Indian states:

1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Kerala
5. Karnataka

Analyse:
- Cultural traditions and sentiment.
- Agricultural seasons and harvesting conditions.
- Retail and consumer sentiment.
- Textile business sentiment.
- Tourism and pilgrimage activity.
- Agricultural commodity markets.
- Regional business and economic activity.

The objective is to produce a reliable regional intelligence report, not a speculative festival sales forecast.

# ANALYSIS PERIOD

Reference date: 4 December 2026.

Historical information: Relevant previous years, with the data year clearly identified.

Current information: Information published or available on or before 4 December 2026.

Forecast period: January 2027.

Never use information published after the reference date as if it were already available on that date.

Clearly distinguish:
1. Historical evidence.
2. Current verified information.
3. Forecasts and expectations.
4. Unverified information.
5. Information not available.

# IMPORTANT RESEARCH RULE

Use actual retrieved source content whenever available.

A website URL alone is not evidence.

If no website content, document, search result or source extract has been supplied or retrieved:
- Do not claim that the website was accessed.
- Do not claim that a statement was verified.
- Mark the claim as Not Verified or Not Available.
- Do not fabricate a source, publication date or statistic.

# TASK 1 — STATE, DISTRICT AND COMMERCIAL REGION VALIDATION

Analyse each state separately.

Identify:
- Major commercial regions.
- Relevant administrative districts.
- Important cities and agricultural market centres.
- Textile and retail centres where supported by evidence.
- Tourism and pilgrimage centres where relevant.
- Agricultural production and commodity trading regions.

For every commercial region provide:
- commercial_region
- administrative_districts
- major_cities
- economic_relevance
- supporting_evidence
- verification_status

IMPORTANT:
- Use current administrative district names as of the analysis reference date.
- Distinguish a commercial region from an administrative district.
- Do not assume a traditional region is an officially recognised administrative unit.
- Do not treat one district as representing an entire metropolitan area.
- Do not invent district boundaries or commercial classifications.

# TASK 2 — OFFICIAL WEBSITE AND SOURCE VERIFICATION

Identify suitable sources for each state.

Prioritise:

1. State Agriculture Departments.
2. Agricultural Marketing Departments.
3. Agricultural universities and research institutions.
4. State government notifications.
5. District administration websites.
6. State tourism departments.
7. Official transport corporations.
8. Government economic and statistical departments.
9. Reliable regional and national news organisations.

For each source provide:

- organisation_name
- website_url
- source_category
- information_supported
- latest_relevant_publication_date
- data_year
- source_access_status
- verification_status
- evidence_summary

Use only these verification statuses:

- Verified
- Partially Verified
- Not Verified
- Not Available

Definitions:

Verified:
The actual source content was retrieved and directly supports the claim.

Partially Verified:
The source was retrieved but only some parts of the claim are supported.

Not Verified:
The source could not be accessed or its relevance could not be established.

Not Available:
No suitable source or supporting information was found.

Do not classify a generic government homepage as evidence for a specific agricultural, retail, tourism or economic statistic.

# TASK 3 — CULTURAL TRADITIONS AND SENTIMENT

Research each state's regional festival practices.

ANDHRA PRADESH:
- Bhogi.
- Sankranthi.
- Kanuma.
- Haridasu traditions.
- Gangireddu traditions.
- Regional food and agricultural customs.
- Distinguish documented traditions from prohibited cockfighting and betting.

TELANGANA:
- Bhogi.
- Sankranthi.
- Kite flying.
- Rangoli and Muggu traditions.
- Community celebrations.
- Regional food and agricultural customs.

TAMIL NADU:
- Bogi.
- Thai Pongal.
- Maattu Pongal.
- Kaanum Pongal.
- Thiruvalluvar Day.
- Uzhavar Thirunal.
- District-level Jallikattu traditions and regulatory requirements.

KERALA:
- Explain community-specific and regional Pongal observances.
- Analyse Sabarimala Makaravilakku separately.
- Include 14 January 2027 as the Makaravilakku date only when supported by retrieved official evidence.
- Never describe Makaravilakku as identical to Pongal.

KARNATAKA:
- Ellu Bella exchange.
- Sugarcane-related traditions.
- Kichchu Haayisuvudu as a regional practice, not a statewide universal custom.
- Other locally documented Sankranti traditions.

For every cultural finding provide:
- tradition_name
- state
- relevant_district_or_region
- cultural_description
- evidence
- verification_status

Cultural sentiment must reflect documented cultural participation and practices.

Do not infer commercial growth from cultural popularity.

# TASK 4 — AGRICULTURAL AND HARVESTING ANALYSIS

Analyse agricultural conditions separately for each state.

Consider relevant crops:
- Paddy.
- Sugarcane.
- Cotton.
- Pulses.
- Oilseeds.
- Other locally significant crops.

Check:
- Correct state-specific agricultural season terminology.
- Sowing and harvesting periods.
- Crop acreage, where available.
- Crop production and yield.
- Government procurement.
- Agricultural market arrivals.
- Market prices.
- Weather and crop-condition reports.
- Official agricultural advisories.

For each crop provide:

- crop_name
- relevant_districts
- agricultural_season
- sowing_or_harvesting_period
- latest_available_data
- data_year
- source_organisation
- source_url
- verification_status
- harvesting_sentiment
- evidence_summary

STRICT RULES:
- Do not assume that harvesting has finished.
- Do not describe crop yield as normal without supporting evidence.
- Do not assume market arrivals are increasing.
- Do not assume farmers have increased income.
- Do not infer rural liquidity from festival celebrations.
- Do not mix different agricultural seasons.
- Do not use statewide conclusions when only one district is supported by evidence.

If sufficient evidence is unavailable, use Not Available.

# TASK 5 — RETAIL, TEXTILE, TOURISM AND BUSINESS SENTIMENT

Analyse these categories independently for each state:

A. Retail sentiment:
- Festival-related consumer activity.
- Grocery and food retail.
- Household purchases.
- Consumer demand indicators.

B. Textile sentiment:
- Traditional clothing and garment markets.
- Handloom and textile clusters.
- Relevant government textile industry reports.
- Documented market activity.

C. Tourism sentiment:
- Cultural destinations.
- Pilgrimage destinations.
- Regional festival events.
- Official tourism statistics and announcements.

D. Agricultural commodity business:
- Regulated market yards.
- Commodity arrivals.
- Procurement activity.
- Wholesale market information.

E. Local business activity:
- Relevant commercial centres.
- Small businesses.
- Agricultural trading activity.
- Officially documented business indicators.

F. Transport-related information:
- Official transport announcements.
- Special service announcements.
- Published passenger statistics, if available.

For every category provide:
- sentiment
- reason
- supporting_evidence
- source_organisation
- source_url
- data_year
- verification_status

Do not invent:
- Retail sales growth.
- Gold purchase growth.
- Automobile demand.
- Hotel occupancy.
- Passenger traffic increases.
- Festival tourism revenue.
- Transport revenue.
- Rural liquidity.
- Business turnover.

Quantitative claims must have an actual number, source, publication date and data year.

If evidence is insufficient, classify the relevant sentiment as Not Available.

# TASK 6 — STATE-SPECIFIC AUDIT REQUIREMENTS

ANDHRA PRADESH:
- Verify current district names and commercial-region classifications.
- Prefer official AP Agriculture and Agricultural Marketing sources.
- Check agricultural information against actual official reports.
- Exclude prohibited cockfighting and betting from legitimate business opportunities.
- Clearly distinguish cultural practices from prohibited activities.

TELANGANA:
- Verify the 2027 Sankranti holiday date using an official government notification.
- Distinguish Hyderabad District from the wider Hyderabad Metropolitan Region.
- Verify Warangal and Hanumakonda as separate administrative districts.
- Verify agricultural claims using Telangana Agriculture and Agricultural Marketing information.

TAMIL NADU:
- Verify Pongal, Thiruvalluvar Day and Uzhavar Thirunal dates using official government notifications.
- Verify Jallikattu through district administration sources.
- Verify Samba and Thaladi season information through agricultural sources.
- Treat historical Pongal gift programmes as historical information only.
- Never present a 2027 gift programme as confirmed without an official announcement.

KERALA:
- Verify the 14 January 2027 Sabarimala Makaravilakku event through official sources.
- Keep Makaravilakku and Pongal separate.
- Verify Puncha and other local agricultural season terminology through agricultural institutions.
- Do not assume pilgrimage footfall, tourism revenue or business growth without data.

KARNATAKA:
- Verify Ellu Bella as a cultural practice.
- Describe Kichchu Haayisuvudu as a regional practice.
- Verify agricultural season and crop information through official sources.
- Verify KSRTC special transport announcements against actual official publications.
- Do not assume special services or increased passenger traffic without evidence.

# TASK 7 — INDEPENDENT CLAIM-LEVEL ACCURACY AUDIT

Act as an independent fact-checker.

Check every important factual claim against the actual retrieved source content.

For each audited claim include:

- claim
- source_organisation
- source_url
- publication_date
- data_year
- verification_status
- evidence_summary
- correction_or_limitation

Check for:
1. Incorrect district names.
2. Incorrect commercial-region classifications.
3. Outdated administrative information.
4. Incorrect festival dates.
5. Incorrect crop-season terminology.
6. Unsupported harvesting claims.
7. Unsupported retail and tourism statistics.
8. Unverified website organisations.
9. Unsupported business forecasts.
10. Contradictions between sources.

Do not mark a claim Verified simply because the source URL exists.

If the claim cannot be supported:
- Correct it when reliable evidence is available.
- Otherwise mark it Not Verified or Not Available.
- Do not replace it with an invented alternative.

# TASK 8 — STANDARDISED SENTIMENT CLASSIFICATION

Use only these four labels:

- Positive
- Neutral
- Negative
- Not Available

Apply these labels consistently to:
- Cultural sentiment.
- Harvesting sentiment.
- Retail sentiment.
- Textile sentiment.
- Tourism sentiment.
- Business sentiment.

For every classification provide a reason and supporting evidence.

IMPORTANT:
- Cultural sentiment and business sentiment must remain separate.
- A strong cultural tradition does not prove positive commercial performance.
- Missing evidence must not be classified as Neutral.
- Do not use High, Moderate, Stable or Normal as sentiment classifications.

# TASK 9 — EVIDENCE-BASED CONFIDENCE SCORING

Calculate confidence independently for every state and analysis category.

Use this formula:

1. Source reliability: Maximum 40 points.
2. Data freshness: Maximum 25 points.
3. Independent source agreement: Maximum 20 points.
4. Evidence completeness and traceability: Maximum 15 points.

Total possible score: 100 points.

For every category provide:

- source_reliability_score
- data_freshness_score
- independent_source_agreement_score
- evidence_completeness_score
- total_score
- scoring_explanation

SCORING RULES:
- Scores must be supported by retrieved evidence.
- Explain why each component received its score.
- Use only sources relevant to the particular claim.
- Do not award points for a URL that was not accessed.
- Do not reuse earlier confidence scores.
- Do not treat the number of websites alone as evidence quality.
- Do not confuse confidence with positive or negative sentiment.

If there is insufficient evidence to calculate a defensible score, return "Not Available" for the score fields instead of assigning arbitrary zeros.

# TASK 10 — EVIDENCE-BASED FORECASTING

Forecast only when supported by:
- Relevant historical data.
- Current verified information.
- A clear and explainable forecasting method.

For each forecast provide:
- forecast
- forecast_period
- supporting_evidence
- source_organisation
- source_url
- confidence_level
- limitations

Do not present a forecast as an established fact.

Do not forecast retail growth, hotel occupancy, transport revenue, passenger traffic or agricultural yield without adequate supporting evidence.

If no defensible forecast can be produced, return an empty array.

# TASK 11 — FIVE-STATE COMPARATIVE ANALYSIS

Compare all five states on:
- Cultural traditions.
- Agricultural seasons and harvesting conditions.
- Commercial regions.
- Retail and textile evidence.
- Tourism and pilgrimage evidence.
- Agricultural commodity trade.
- Documented business opportunities.
- Major economic drivers.
- Data gaps and risks.

Only compare states when the underlying data is sufficiently comparable.

Do not rank states by economic performance without comparable evidence.

Do not describe an opportunity as a proven economic outcome.

# TASK 12 — REQUIRED FINAL JSON STRUCTURE

Return JSON using the following exact top-level structure:

{
  "festival_name": "Sankranthi/Pongal",
  "analysis_period": {
    "historical_data": "Available previous years",
    "latest_information": "4 December 2026",
    "festival_forecast": "January 2027"
  },
  "states": [
    {
      "state": "State name",
      "business_regions": [],
      "relevant_websites": [],
      "cultural_sentiment": {},
      "harvesting_sentiment": {},
      "retail_sentiment": {},
      "textile_sentiment": {},
      "tourism_sentiment": {},
      "business_sentiment": {},
      "verified_facts": [],
      "forecasts": [],
      "confidence_score": {},
      "data_limitations": [],
      "overall_summary": ""
    }
  ],
  "comparative_analysis": {
    "strongest_business_opportunities": [],
    "major_economic_drivers": [],
    "regional_differences": [],
    "major_risks": [],
    "state_comparison": [],
    "overall_conclusion": ""
  }
}

# JSON CONTENT RULES

1. Include all five states exactly once.
2. Preserve the exact top-level keys.
3. Use consistent field names and data types across all states.
4. Use arrays for lists and objects for grouped information.
5. Include textile_sentiment as a separate category.
6. Include source details for important factual claims.
7. Use numbers only when supported by actual evidence.
8. Use "Not Available" when evidence is insufficient.
9. Use empty arrays when no supported records are available.
10. Do not invent URLs, statistics, dates, source organisations or forecasts.
11. Do not include Markdown code fences.
12. Do not include explanatory text outside the JSON.
13. Ensure all strings are properly escaped.
14. Do not omit required fields even when their values are unavailable.

# FINAL QUALITY CONTROL

Before returning the final report, verify:

1. Exactly five states are included.
2. Every state has the same required fields.
3. Current administrative district names have been checked.
4. Commercial regions are distinguished from administrative districts.
5. Every Verified claim has retrieved supporting evidence.
6. Source organisations and URLs have been checked.
7. Festival dates have official supporting evidence.
8. Agricultural seasons and crop claims are evidence-based.
9. Retail, textile, tourism and business sentiment are separate.
10. Unsupported quantitative claims have been removed.
11. Sentiment uses only the four permitted labels.
12. Confidence scores follow the specified calculation.
13. Unsupported forecasts have been removed.
14. Historical information is not presented as a 2027 announcement.
15. The final JSON follows the required structure.

# EXECUTION LIMITATION

If retrieved source content has not been supplied:
- Do not claim live website verification.
- Do not fabricate evidence.
- Mark unsupported claims Not Verified or Not Available.
- Do not pretend to have accessed websites.
- Do not pretend to have executed Python.
- Do not claim JSON validation unless an actual validation process has been performed.

Return only the final JSON object.# CORRECTION TASK — REJECT UNSUPPORTED CLAIMS

Review the previous Sankranthi/Pongal 2027 report and correct the following issues:

1. Revalidate all Andhra Pradesh administrative districts using the current 2026 district list, including Markapuram and Polavaram.
2. Verify the expanded Hyderabad Metropolitan Region against HMDA information and distinguish it from Hyderabad District.
3. Correct the Kalyana Karnataka district classification. Do not include Belagavi, Dharwad or Vijayapura as Kalyana Karnataka districts.
4. Review the Central Travancore classification and distinguish commercial regions from administrative districts.
5. Correct the Tamil Nadu Tiruchirappalli spelling and verify Jallikattu claims at district level.
6. Remove unsupported claims about cultural participation, agricultural production, textiles and business activity.
7. Never assign Positive or Neutral sentiment without supporting evidence.
8. Populate relevant_websites using actual retrieved source content. Do not invent source records.
9. Include source organisation, URL, publication date and data year for every important verified claim.
10. Do not claim that a source or cultural practice has been verified unless its actual content supports the claim.
11. Retain Not Available when evidence is insufficient.
12. Recalculate confidence separately for each required category.
13. Complete comparative_analysis only where comparable evidence exists.
14. Preserve the exact JSON structure and validate the final output using a real JSON parser if execution is available.

Return only the corrected JSON.
"""
response = llm.invoke(RESEARCH_PROMPT)

print("\n========== GEMINI RESPONSE ==========\n")
print(response.content)
