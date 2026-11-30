// Curated YouTube references. The Masar notebooks, not these videos, define the lab.
function video(id, title, provider, summary, { seconds, language = 'English' } = {}) {
  return { id, title, provider, summary, language,
    href: 'https://www.youtube.com/watch?v=' + id + (seconds ? '&t=' + seconds + 's' : '') };
}

export const WORKFLOW_VIDEOS = {
  colab: video('uAm6oQX678Q', 'Get started with Google Colab', 'Colab walkthrough', 'Open a notebook, run a cell, and see where to save or download your work.', { language: 'Arabic' }),
  fork: video('-RZ03WHqkaY', 'Make your own GitHub fork', 'GitHub', 'Watch the forking part, then fork Masar once. Use the same fork for all five days.'),
  git: video('ACOiGZoqC8w', 'Git and GitHub: what is the difference?', 'Elzero Web School', 'If version control is new to you, start with the vocabulary. Terminal commands are optional here.', { language: 'Arabic' }),
  drive: video('mSqn-J3pCSI', 'Connect Google Drive to Colab', 'Colab walkthrough', 'Watch the Drive section. Keep Masar’s full handoff ZIP in Drive for the next lab.', { language: 'Arabic' }),
  notebook: video('mDMCDpMzgGs', 'Download an executed notebook and upload it to GitHub', 'Colab walkthrough', 'Use this route if the GitHub save option is missing. Keep the notebook’s outputs and its original day folder.'),
  upload: video('tlu5e0TxSzo', 'Upload files using the GitHub website', 'GitHub', 'Use Add file → Upload files for the extracted evidence, preserving the repository paths.', { seconds: 19 }),
  sha: video('PwxFr8B5lHI', 'Find the final commit SHA', 'GitHub walkthrough', 'After your last upload, open the latest commit on your submission branch and copy its full identifier.'),
};

export const DAY_VIDEOS = {
  1: {
    prompt: 'Think about this in Masar: why do two raw deliveries of one trip still belong in Bronze?',
    primary: [video('mvMNrkQl-zw', 'Understand Bronze, Silver, and Gold', 'Databricks', 'See how raw, trusted, and serving layers each have a different job.')],
    extra: [
      video('PQFWQmL3fLY', 'Warehouse, lake, or lakehouse?', 'IBM Technology', 'See how these architectures differ before writing your own architecture decision.'),
      video('VZ7EHLdrVo0', 'What is Apache Spark?', 'IBM Technology', 'Get oriented before running the PySpark cells in Colab.'),
    ],
  },
  2: {
    prompt: 'Think about this in Masar: a late trip can be new, but a replay of a trip you already processed must not increase the Silver count.',
    primary: [video('JiKzrE4Ag3E', 'Build a first dbt model and test it', 'dbt walkthrough', 'Focus on what a model builds and what a test checks. Run Masar’s supplied models; SQL authoring is not required.')],
    extra: [
      video('OW5OgsLpDCQ', 'Understand ETL before comparing it with ELT', 'IBM Technology', 'Locate the transform step. Then use the Masar slides to compare when it runs in ELT.'),
      video('wN3pWE0QZFY', 'See how PySpark handles duplicate records', 'PySpark walkthrough', 'Look for the business key and the rule used to choose the winning row.'),
    ],
  },
  3: {
    prompt: 'Think about this in Masar: apply the approved fare correction once, then compare the Delta versions.',
    primary: [
      video('BMO90DI82Dc', 'See Delta Lake transactions and history', 'Databricks', 'Jump in at 1:55 for ACID; see schema checks at 3:15, time travel at 4:06, and MERGE at 5:38.', { seconds: 115 }),
    ],
    extra: [],
  },
  4: {
    prompt: 'Think about this in Masar: a Kafka offset marks a delivery, not a unique business event. A failed quality check blocks data before it is served.',
    primary: [
      video('mAg9tCztTjc', 'Lab 05 · Kafka topics', 'Confluent Developer', 'Start here: understand where producers write events.'),
      video('8L-1HSTf97E', 'Lab 05 · Partitions and ordering', 'Confluent Developer', 'See why records have an order inside a partition.'),
      video('mHaVGVLyfB4', 'Lab 05 · Consumers and offsets', 'Confluent Developer', 'Connect the consumer’s progress to the replay you see in Masar.'),
      video('5S0lNuHLIPk', 'Lab 06 · Define a rule and validate data in GX Core', 'Great Expectations', 'Jump to the Expectation and validation demo. In Masar, quarantine the failed rows with reasons, then rerun validation.', { seconds: 224 }),
    ],
    extra: [
      video('v-GHBmL3KmI', 'Understand Spark streaming checkpoints', 'Structured Streaming walkthrough', 'Use this if you want more context for pausing and resuming the query.'),
      video('jfg9wBJBtKk', 'What is data observability?', 'IBM Technology', 'Connect freshness, volume, and lineage to the monitoring evidence you record.'),
    ],
  },
  5: {
    prompt: 'Think about this in Masar: define what one row represents before you join tables or build a feature.',
    primary: [
      video('kiVXI7zjSzY', 'Distinguish facts and dimensions in a star schema', 'Guy in a Cube', 'Watch for table grain. Masar uses this idea to avoid counting the same fare more than once. You do not need Power BI.'),
      video('868Im_eF5og', 'Understand features and future-data leakage', 'The Data and AI Guy', 'Ask what was available at the prediction cutoff. A future outcome that is not yet observed is not zero.'),
    ],
    extra: [],
  },
};
