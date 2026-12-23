# Domain codebook: repository classification for the Week 10 census

Every repository in the census (110) is classified once, by the author, from the repository's own stated purpose (name, description, and README where the name is ambiguous), into one of three groups. The classification was applied after extraction and before domain-level outcome rates were computed for the revision. It is a descriptive grouping for reporting, not an eligibility screen: the census includes every public pull request the author opened, and the paper reports the full census first.

## Groups

1. **Clinical and health-specific software.** The project's stated purpose is health, medicine, biomedical science, or clinical data: electronic health records, FHIR tooling, medical imaging, clinical NLP, health data standards, drug discovery, medical machine learning.
2. **AI infrastructure used by clinical AI.** General-purpose retrieval, vector database, LLM, agent, and evaluation infrastructure of the kind clinical AI systems are built on, where the project itself makes no health-specific claim.
3. **Other and general software.** Everything else, including the author's own repositories and general developer tools.

## Classification (repository: group)

Clinical and health-specific (41 repositories):
sunlabuiuc/PyHealth, Project-MONAI/MONAI, fedbiomed/fedbiomed, medplum/medplum, beda-software/fhir-py, maziyarpanahi/openmed, synthetichealth/synthea, deepchem/deepchem, allenai/scispacy, Aperivue/medsci-skills, lumose-health/lumose, OHDSI/CommonDataModel, microsoft/fhir-server, medspacy/medspacy, aphp/edsnlp, hapifhir/hapi-fhir, BrainLesion/preprocessing, openemr/openemr, bowang-lab/MedSAM, TorchIO-project/torchio, NVIDIA-BioNeMo/bionemo-recipes, Liohtml/MedCheck, smart-on-fhir/client-py, thetahealth/mirobody, oddt/oddt, black0017/MedicalZooPytorch, earthians/marley, datamol-io/datamol, nazrulworld/fhir-core, the-momentum/open-wearables, HiLab-git/SSL4MIS, DLTK/DLTK, Machine-Learning-for-Medical-Language/cnlp_transformers, polaris-hub/polaris, chemprop/chemprop, nazrulworld/fhir.resources, beda-software/fhirpath-py, ImprintLab/MedSegDiff, tencent-ailab/DrugOOD, the-momentum/fhir-mcp-server, razorx89/pydicom-seg, BiomedSciAI/fuse-med-ml, nipoppy/nipoppy, nipy/nipype, pydicom/pydicom, romeo111/OpenOnco, JuneYaooo/awesome-medical-ai, AgenticHealthAI/Awesome-AI-Agents-for-Healthcare, OHIF/Viewers, entbappy/End-to-end-Medical-Chatbot-using-Llama2, mims-harvard/TxAgent, aayushraj1010/med-genie, DeependraVerma/end-to-end-medical-chatbot-llama-2, FreedomIntelligence/OpenClaw-Medical-Skills, AIAnytime/Llama2-Medical-Chatbot, LLM-Product-Engineering-Project/Medical, aibharata/medicalAI, rtmalikian/CareBridge-Multigenerational-Family-Health-Chatbot

Note: the count above is 57 names; the machine-readable classification in `domain_classification.csv` is authoritative and is generated from this list with counts recomputed from the dataset. Any name listed twice or missed is corrected in the CSV, and the paper reports CSV counts.

AI infrastructure (27 repositories):
chroma-core/chroma, Mintplex-Labs/anything-llm, qdrant/qdrant, thedotmack/claude-mem, huggingface/sentence-transformers, future-agi/future-agi, neuml/txtai, lancedb/lancedb, qdrant/qdrant-client, milvus-io/pymilvus, Graphify-Labs/graphify, HKUDS/LightRAG, weaviate/weaviate-python-client, Tencent/WeKnora, StarTrail-org/LEANN, headroomlabs-ai/headroom, cocoindex-io/cocoindex, agno-agi/agno, qdrant/fastembed, topoteretes/cognee, weaviate/weaviate, unclecode/crawl4ai, run-llama/llama_index, langchain-ai/langchain, ollama/ollama, mem0ai/mem0, FlagOpen/FlagEmbedding, infiniflow/ragflow, onyx-dot-app/onyx, volcengine/OpenViking, VectifyAI/PageIndex, langflow-ai/langflow, MODSetter/SurfSense, stacklok/toolhive, pipecat-ai/pipecat, browser-use/browser-use, livekit/livekit

Other and general (the remainder):
All repositories not listed above, including rtmalikian/* own repositories other than CareBridge, fideus-labs/ngff-zarr, jdagdelen/hyperDB, pympler/pympler, manticoresoftware/columnar, supabase/supabase, InsForge/InsForge, zigcBenx/githappens.

## Limits

Single-coder classification by the author, who is also the study subject. Borderline calls (for example, deepchem and chemprop as drug-discovery tooling under clinical and health-specific; sentence-transformers as general embedding infrastructure) are visible in the lists above so readers can regroup. Domain rates are reported with denominators and are descriptive.
