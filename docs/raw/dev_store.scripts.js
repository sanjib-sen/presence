
// When served from a public origin (e.g., seed.cognitum.one), default
// nav links + future fetch() calls to the canonical local seed at
// http://169.254.42.1 instead of resolving to the public host (which
// only serves static HTML).
(function(){
  var hn=location.hostname;
  var isSeed=(/^169\.254\./.test(hn)||/^192\.168\./.test(hn)||/^10\./.test(hn)||/^172\.(1[6-9]|2[0-9]|3[01])\./.test(hn)||hn==='localhost'||hn==='127.0.0.1'||hn.endsWith('.local'));
  if(isSeed)return;
  var SEED='http://169.254.42.1';
  document.querySelectorAll('a[href]').forEach(function(a){
    var p=a.getAttribute('href');
    if(!p||p.charAt(0)!=='/'||p.indexOf('//')===0)return;
    a.href=SEED+p;
  });
  // Wrap fetch() so relative /api/v1/... calls hit the local seed.
  var __origFetch=window.fetch;
  window.fetch=function(input,init){
    if(typeof input==='string'&&input.charAt(0)==='/'&&input.indexOf('//')!==0){
      input=SEED+input;
    }
    return __origFetch.call(this,input,init);
  };
})();

const COGS_PER_PAGE = 12;
const COGS = [
  // Health & Medical
  {id:'sleep-apnea',name:'Sleep Apnea Detector',desc:'Detects obstructive/central sleep apnea via breathing cessation patterns',cat:'health',icon:'\u{1F634}',ver:'1.2.0',size:24,diff:'Medium',featured:false,
   full:'Monitors breathing patterns during sleep to detect obstructive and central sleep apnea events. Uses CSI amplitude variance to identify cessation periods.',
   events:['apnea_event','breathing_cessation','ahi_score'],hw:'ESP32-S3',input:'CSI breathing',repo:'cognitum-one/cogs'},
  {id:'cardiac-arrhythmia',name:'Cardiac Arrhythmia',desc:'Irregular heartbeat, tachycardia, bradycardia detection via micro-motion',cat:'health',icon:'\u{1F493}',ver:'1.1.0',size:28,diff:'Hard',featured:false,
   full:'Detects cardiac rhythm anomalies through micro-motion analysis of chest wall movements captured via WiFi CSI.',
   events:['arrhythmia_detected','tachycardia','bradycardia','heart_rate'],hw:'ESP32-S3',input:'CSI micro-motion',repo:'cognitum-one/cogs'},
  {id:'respiratory-distress',name:'Respiratory Distress',desc:'Tachypnea, labored breathing, Cheyne-Stokes pattern recognition',cat:'health',icon:'\u{1F4A8}',ver:'1.0.1',size:22,diff:'Hard',featured:false,
   full:'Identifies respiratory distress patterns including tachypnea, labored breathing, and Cheyne-Stokes respiration through CSI breathing analysis.',
   events:['respiratory_distress','tachypnea','cheyne_stokes','breathing_rate'],hw:'ESP32-S3',input:'CSI breathing',repo:'cognitum-one/cogs'},
  {id:'gait-analysis',name:'Gait Analysis',desc:'Parkinsonian gait, post-stroke asymmetry, fall-risk scoring',cat:'health',icon:'\u{1F6B6}',ver:'1.3.0',size:32,diff:'Hard',featured:false,
   full:'Analyzes walking patterns to detect Parkinsonian gait, post-stroke asymmetry, and generates fall-risk scores using temporal gait parameters.',
   events:['gait_score','fall_risk','asymmetry_detected','parkinsonian_gait'],hw:'ESP32-S3',input:'CSI motion, presence',repo:'cognitum-one/cogs'},
  {id:'seizure-detect',name:'Seizure Detection',desc:'Tonic-clonic seizure detection via rhythmic involuntary motion',cat:'health',icon:'\u{26A1}',ver:'1.0.0',size:20,diff:'Hard',featured:false,
   full:'Detects tonic-clonic seizures through analysis of rhythmic involuntary motion patterns in CSI data. Triggers immediate alerts.',
   events:['seizure_detected','seizure_ended','alert'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'vital-trend',name:'Vital Trend',desc:'Long-term breathing/heart rate trending with NEWS2 scoring',cat:'health',icon:'\u{1F4C8}',ver:'1.1.0',size:18,diff:'Medium',featured:false,
   full:'Tracks breathing and heart rate over extended periods, computing NEWS2 early warning scores for clinical deterioration prediction.',
   events:['vital_trend','news2_score','trend_alert'],hw:'ESP32-S3',input:'CSI vitals',repo:'cognitum-one/cogs'},
  {id:'dream-stage',name:'Dream Stage',desc:'Sleep stage classification (REM/NREM/deep) from motion patterns',cat:'health',icon:'\u{1F319}',ver:'0.9.0',size:26,diff:'Hard',featured:false,
   full:'Classifies sleep stages including REM, NREM, and deep sleep using motion density and breathing rate patterns captured through WiFi CSI.',
   events:['sleep_stage','rem_detected','deep_sleep','sleep_quality'],hw:'ESP32-S3',input:'CSI motion, breathing',repo:'cognitum-one/cogs'},
  {id:'breathing-sync',name:'Breathing Sync',desc:'Multi-person breathing synchronization detection',cat:'health',icon:'\u{1F932}',ver:'0.8.0',size:20,diff:'Medium',featured:false,
   full:'Detects breathing synchronization between multiple people in a room, useful for meditation groups, therapy sessions, and research.',
   events:['sync_detected','sync_ratio','person_count'],hw:'ESP32-S3',input:'CSI breathing',repo:'cognitum-one/cogs'},

  // Security & Safety
  {id:'intrusion',name:'Intrusion Detection',desc:'Unauthorized human entry detection with zone awareness',cat:'security',icon:'\u{1F6A8}',ver:'2.0.0',size:16,diff:'Easy',featured:false,
   full:'Detects unauthorized human entry into monitored zones using CSI presence detection with configurable sensitivity and zone boundaries.',
   events:['intrusion_detected','zone_breach','alert'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'perimeter-breach',name:'Perimeter Breach',desc:'Multi-zone perimeter monitoring with directional detection',cat:'security',icon:'\u{1F6E1}',ver:'1.5.0',size:22,diff:'Medium',featured:false,
   full:'Monitors multiple perimeter zones with directional detection to identify approach direction and breach attempts.',
   events:['perimeter_breach','approach_detected','direction','zone_id'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'weapon-detect',name:'Weapon Detection',desc:'Metallic object detection via CSI amplitude anomalies',cat:'security',icon:'\u{1F50D}',ver:'0.7.0',size:30,diff:'Hard',featured:false,
   full:'Detects metallic objects through CSI amplitude anomaly analysis. Experimental capability for security screening augmentation.',
   events:['metallic_anomaly','amplitude_spike','alert'],hw:'ESP32-S3',input:'CSI amplitude',repo:'cognitum-one/cogs'},
  {id:'tailgating',name:'Tailgating',desc:'Multi-person rapid succession passage detection at entry points',cat:'security',icon:'\u{1F6AA}',ver:'1.2.0',size:18,diff:'Medium',featured:false,
   full:'Detects tailgating at access points by identifying multiple persons passing in rapid succession through a monitored doorway.',
   events:['tailgate_detected','person_count','passage_interval'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'loitering',name:'Loitering',desc:'Prolonged stationary presence detection with time thresholds',cat:'security',icon:'\u{23F1}',ver:'1.0.0',size:14,diff:'Easy',featured:false,
   full:'Detects prolonged stationary presence in monitored zones, triggering alerts when configurable dwell time thresholds are exceeded.',
   events:['loitering_detected','dwell_time','zone_id'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'panic-motion',name:'Panic Motion',desc:'High-energy erratic movement detection for emergency response',cat:'security',icon:'\u{1F3C3}',ver:'1.1.0',size:16,diff:'Medium',featured:false,
   full:'Identifies high-energy erratic movement patterns indicative of panic, fights, or emergency situations requiring immediate response.',
   events:['panic_detected','energy_level','motion_pattern','alert'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'prompt-shield',name:'Prompt Shield',desc:'CSI signal integrity verification vs replay/injection attacks',cat:'security',icon:'\u{1F6E1}',ver:'1.0.0',size:20,diff:'Hard',featured:false,
   full:'Verifies CSI signal integrity to detect replay attacks and injection attempts that could fool other cogs into false readings.',
   events:['integrity_violation','replay_detected','injection_attempt'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'behavioral-profiler',name:'Behavioral Profiler',desc:'Behavioral anomaly scoring from routine pattern deviation',cat:'security',icon:'\u{1F9E0}',ver:'0.9.0',size:26,diff:'Hard',featured:false,
   full:'Builds behavioral baselines and scores anomalies based on deviation from learned routine patterns over time.',
   events:['anomaly_score','routine_deviation','profile_update'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},

  // Smart Building
  {id:'occupancy-zones',name:'Occupancy Zones',desc:'Zone-level occupancy mapping for space utilization',cat:'building',icon:'\u{1F3E2}',ver:'2.1.0',size:18,diff:'Easy',featured:false,
   full:'Maps occupancy at zone level for space utilization analytics. Supports multiple zones per seed with configurable boundaries.',
   events:['zone_occupancy','total_count','utilization_pct'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'hvac-presence',name:'HVAC Presence',desc:'HVAC control integration with arrival/departure prediction',cat:'building',icon:'\u{2744}',ver:'1.4.0',size:16,diff:'Easy',featured:false,
   full:'Integrates with HVAC systems to optimize heating/cooling based on presence detection with arrival and departure prediction.',
   events:['presence_changed','arrival_predicted','departure_predicted','hvac_signal'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'lighting-zones',name:'Lighting Zones',desc:'Presence-triggered zone lighting with dimming profiles',cat:'building',icon:'\u{1F4A1}',ver:'1.2.0',size:14,diff:'Easy',featured:false,
   full:'Controls zone lighting based on presence with configurable dimming profiles, timeout periods, and ambient light awareness.',
   events:['light_on','light_off','dim_level','zone_id'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'elevator-count',name:'Elevator Count',desc:'Real-time occupant counting in elevator cabs',cat:'building',icon:'\u{1F6D7}',ver:'1.0.0',size:16,diff:'Medium',featured:false,
   full:'Counts occupants in elevator cabs in real-time for capacity management and compliance with load limits.',
   events:['occupant_count','capacity_warning','door_event'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'meeting-room',name:'Meeting Room',desc:'Meeting state tracking with room utilization analytics',cat:'building',icon:'\u{1F4CB}',ver:'1.3.0',size:18,diff:'Easy',featured:false,
   full:'Tracks meeting room state (empty, occupied, in-meeting) with utilization analytics and no-show detection.',
   events:['room_state','utilization','no_show','meeting_end'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'energy-audit',name:'Energy Audit',desc:'Occupancy schedule learning for building energy optimization',cat:'building',icon:'\u{1F50B}',ver:'1.0.0',size:22,diff:'Medium',featured:false,
   full:'Learns occupancy schedules over time to generate energy optimization recommendations and integrate with BMS systems.',
   events:['schedule_learned','energy_recommendation','occupancy_pattern'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},

  // Retail & Hospitality
  {id:'queue-length',name:'Queue Length',desc:"Queue estimation + wait time prediction via Little's Law",cat:'retail',icon:'\u{1F465}',ver:'1.1.0',size:18,diff:'Medium',featured:false,
   full:"Estimates queue length and predicts wait times using Little's Law applied to CSI presence and motion data at service points.",
   events:['queue_length','wait_time','service_rate','alert'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'dwell-heatmap',name:'Dwell Heatmap',desc:'Dwell time per zone for customer engagement analysis',cat:'retail',icon:'\u{1F5FA}',ver:'1.0.0',size:20,diff:'Medium',featured:false,
   full:'Generates dwell time heatmaps per zone to analyze customer engagement patterns and optimize store layouts.',
   events:['dwell_time','zone_heatmap','engagement_score'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'customer-flow',name:'Customer Flow',desc:'Bidirectional foot traffic counting with entry/exit tracking',cat:'retail',icon:'\u{1F6B6}',ver:'1.5.0',size:16,diff:'Easy',featured:false,
   full:'Counts foot traffic bidirectionally at entry/exit points with time-series data for peak analysis and conversion tracking.',
   events:['entry_count','exit_count','net_occupancy','peak_detected'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'table-turnover',name:'Table Turnover',desc:'Restaurant table occupancy state tracking and analytics',cat:'retail',icon:'\u{1F37D}',ver:'1.0.0',size:14,diff:'Easy',featured:false,
   full:'Tracks restaurant table states (empty, seated, eating, waiting for check) with turnover rate analytics.',
   events:['table_state','turnover_rate','occupancy_pct','avg_duration'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'shelf-engagement',name:'Shelf Engagement',desc:'Customer product interaction and browsing detection',cat:'retail',icon:'\u{1F6D2}',ver:'0.8.0',size:22,diff:'Medium',featured:false,
   full:'Detects customer interaction with product shelves including browsing duration, reach events, and engagement scoring.',
   events:['shelf_interaction','browse_time','reach_event','engagement_score'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},

  // Industrial
  {id:'forklift-proximity',name:'Forklift Proximity',desc:'Pedestrian-forklift proximity alerts (LIFE SAFETY)',cat:'industrial',icon:'\u{26A0}',ver:'2.0.0',size:18,diff:'Medium',featured:false,
   full:'LIFE SAFETY system: Alerts when pedestrians enter proximity zones around forklifts. Configurable warning and danger zones.',
   events:['proximity_warning','danger_zone','alert','distance'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'confined-space',name:'Confined Space',desc:'Worker presence/vital monitoring per OSHA requirements',cat:'industrial',icon:'\u{1F477}',ver:'1.2.0',size:24,diff:'Hard',featured:false,
   full:'Monitors worker presence and vital signs in confined spaces per OSHA requirements. Tracks entry/exit and breathing patterns.',
   events:['worker_present','vital_alert','entry','exit','breathing_rate'],hw:'ESP32-S3',input:'CSI presence, breathing',repo:'cognitum-one/cogs'},
  {id:'clean-room',name:'Clean Room',desc:'Personnel count for ISO 14644 cleanroom compliance',cat:'industrial',icon:'\u{1F9EA}',ver:'1.0.0',size:14,diff:'Easy',featured:false,
   full:'Counts personnel in cleanroom environments for ISO 14644 compliance. Alerts when maximum occupancy limits are approached.',
   events:['personnel_count','limit_warning','compliance_status'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'livestock-monitor',name:'Livestock Monitor',desc:'Animal presence, breathing patterns, and escape detection',cat:'industrial',icon:'\u{1F404}',ver:'0.9.0',size:20,diff:'Medium',featured:false,
   full:'Monitors livestock presence, breathing patterns for health, and detects escape events in agricultural settings.',
   events:['animal_present','breathing_anomaly','escape_detected','count'],hw:'ESP32-S3',input:'CSI presence, breathing',repo:'cognitum-one/cogs'},
  {id:'structural-vibration',name:'Structural Vibration',desc:'Seismic activity, mechanical resonance detection',cat:'industrial',icon:'\u{1F3D7}',ver:'0.7.0',size:26,diff:'Hard',featured:false,
   full:'Detects structural vibrations including seismic activity and mechanical resonance using CSI phase variance analysis.',
   events:['vibration_detected','resonance_alert','magnitude','frequency'],hw:'ESP32-S3',input:'CSI phase',repo:'cognitum-one/cogs'},

  // Research & Exotic
  {id:'emotion-detect',name:'Emotion Detection',desc:'Arousal, stress, calm inference from gait + breathing',cat:'research',icon:'\u{1F60A}',ver:'0.6.0',size:30,diff:'Hard',featured:false,
   full:'Infers emotional states (arousal, stress, calm) from combined gait analysis and breathing pattern features. Experimental.',
   events:['emotion_state','arousal_level','stress_score','valence'],hw:'ESP32-S3',input:'CSI motion, breathing',repo:'cognitum-one/cogs'},
  {id:'gesture-language',name:'Gesture Language',desc:'Sign language recognition via Dynamic Time Warping',cat:'research',icon:'\u{1F91F}',ver:'0.5.0',size:28,diff:'Hard',featured:false,
   full:'Recognizes sign language gestures using DTW template matching against WiFi CSI motion signatures.',
   events:['gesture_recognized','confidence','template_id'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'music-conductor',name:'Music Conductor',desc:'Conductor gesture recognition for BPM, dynamics control',cat:'research',icon:'\u{1F3B5}',ver:'0.4.0',size:24,diff:'Hard',featured:false,
   full:'Recognizes conductor gestures to extract BPM, dynamics (forte/piano), and beat patterns for music performance applications.',
   events:['bpm','dynamics','beat','gesture_type'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'plant-growth',name:'Plant Growth',desc:'Plant presence + growth rate + circadian phase tracking',cat:'research',icon:'\u{1F331}',ver:'0.5.0',size:18,diff:'Medium',featured:false,
   full:'Monitors plant presence and estimates growth rate through CSI signal changes. Tracks circadian rhythm phases.',
   events:['growth_rate','circadian_phase','presence','height_estimate'],hw:'ESP32-S3',input:'CSI amplitude',repo:'cognitum-one/cogs'},
  {id:'ghost-hunter',name:'Ghost Hunter',desc:'Anomaly detection via attractor-based environmental baseline',cat:'research',icon:'\u{1F47B}',ver:'0.3.0',size:22,diff:'Medium',featured:false,
   full:'Detects environmental anomalies by building attractor-based baselines and flagging deviations. Entertainment/research use.',
   events:['anomaly_detected','deviation_score','baseline_shift'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'rain-detect',name:'Rain Detection',desc:'Rainfall onset, intensity classification, cessation detection',cat:'research',icon:'\u{1F327}',ver:'0.6.0',size:16,diff:'Medium',featured:false,
   full:'Detects rainfall through CSI signal analysis of environmental reflections. Classifies intensity and detects cessation.',
   events:['rain_onset','rain_intensity','rain_cessation'],hw:'ESP32-S3',input:'CSI amplitude',repo:'cognitum-one/cogs'},
  {id:'time-crystal',name:'Time Crystal',desc:'Period-doubling temporal symmetry breaking detection',cat:'research',icon:'\u{1F48E}',ver:'0.2.0',size:32,diff:'Hard',featured:false,
   full:'Detects period-doubling phenomena and temporal symmetry breaking patterns in CSI time series. Theoretical physics research tool.',
   events:['period_doubling','symmetry_break','temporal_pattern'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'hyperbolic-space',name:'Hyperbolic Space',desc:'Poincare ball hierarchical embeddings for spatial data',cat:'research',icon:'\u{1F30C}',ver:'0.4.0',size:28,diff:'Hard',featured:false,
   full:'Maps spatial relationships into hyperbolic (Poincare ball) space for hierarchical embedding of room topology and motion paths.',
   events:['embedding_updated','hierarchy_detected','curvature'],hw:'ESP32-S3',input:'CSI spatial',repo:'cognitum-one/cogs'},
  {id:'happiness-score',name:'Happiness Score',desc:'Composite well-being from gait energy + affect inference',cat:'research',icon:'\u{1F31F}',ver:'0.3.0',size:24,diff:'Hard',featured:false,
   full:'Computes a composite happiness/well-being score from gait energy, movement fluidity, and breathing-based affect inference.',
   events:['happiness_score','gait_energy','affect_state','wellbeing'],hw:'ESP32-S3',input:'CSI motion, breathing',repo:'cognitum-one/cogs'},

  // Signal Intelligence
  {id:'flash-attention',name:'Flash Attention',desc:'Spatial focus via attention on subcarrier groups',cat:'signal',icon:'\u{26A1}',ver:'1.0.0',size:20,diff:'Hard',featured:false,
   full:'Applies flash attention mechanisms to subcarrier groups for spatial focusing, improving signal-to-noise ratio in dense environments.',
   events:['attention_map','focus_zone','snr_improvement'],hw:'ESP32-S3',input:'CSI subcarriers',repo:'cognitum-one/cogs'},
  {id:'temporal-compress',name:'Temporal Compress',desc:'Multi-tier history compression for efficient storage',cat:'signal',icon:'\u{1F4BE}',ver:'1.1.0',size:16,diff:'Medium',featured:false,
   full:'Compresses temporal CSI history using multi-tier storage: raw (recent), summarized (medium), statistical (long-term).',
   events:['compression_event','tier_promotion','storage_saved'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'coherence-gate',name:'Coherence Gate',desc:'Adaptive gating based on subcarrier coherence scores',cat:'signal',icon:'\u{1F50F}',ver:'1.0.0',size:18,diff:'Hard',featured:false,
   full:'Gates CSI data through coherence scoring, filtering unreliable subcarriers and adapting thresholds to environmental conditions.',
   events:['coherence_score','gate_state','filtered_pct'],hw:'ESP32-S3',input:'CSI phase',repo:'cognitum-one/cogs'},
  {id:'sparse-recovery',name:'Sparse Recovery',desc:'Compressed sensing recovery of lost/corrupted subcarriers',cat:'signal',icon:'\u{1F9E9}',ver:'0.8.0',size:24,diff:'Hard',featured:false,
   full:'Recovers lost or corrupted subcarrier data using compressed sensing techniques for improved signal reliability.',
   events:['recovery_complete','subcarriers_recovered','quality_score'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'person-matching',name:'Person Matching',desc:'Multi-person identity matching via minimum-cut graph',cat:'signal',icon:'\u{1F465}',ver:'0.9.0',size:26,diff:'Hard',featured:false,
   full:'Matches person identities across sessions using minimum-cut graph partitioning of CSI motion signatures.',
   events:['person_matched','identity_score','graph_partition'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'optimal-transport',name:'Optimal Transport',desc:'Wasserstein distance for geometric motion comparison',cat:'signal',icon:'\u{1F4D0}',ver:'0.7.0',size:22,diff:'Hard',featured:false,
   full:'Uses Wasserstein (Earth Mover) distance for geometric comparison of motion distributions across time windows.',
   events:['wasserstein_distance','distribution_shift','motion_similarity'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},

  // AI & Learning
  {id:'dtw-gesture-learn',name:'DTW Gesture Learn',desc:'Online gesture template learning with user enrollment',cat:'ai',icon:'\u{270B}',ver:'1.2.0',size:20,diff:'Medium',featured:false,
   full:'Learns custom gesture templates online through user enrollment. Uses DTW for template matching and adaptation.',
   events:['gesture_learned','template_updated','recognition_event'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'anomaly-attractor',name:'Anomaly Attractor',desc:'Attractor-based anomaly detection with Lyapunov exponents',cat:'ai',icon:'\u{1F300}',ver:'0.9.0',size:28,diff:'Hard',featured:false,
   full:'Builds attractor models of normal behavior and detects anomalies using Lyapunov exponent analysis for chaos quantification.',
   events:['anomaly_detected','lyapunov_exponent','attractor_state'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'meta-adapt',name:'Meta Adapt',desc:'Self-adjusting algorithm parameters via meta-learning',cat:'ai',icon:'\u{1F9EC}',ver:'0.8.0',size:22,diff:'Hard',featured:false,
   full:'Meta-learning system that automatically adjusts algorithm parameters based on environment changes and performance feedback.',
   events:['param_adjusted','performance_score','adaptation_event'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'ewc-lifelong',name:'EWC Lifelong',desc:'Elastic Weight Consolidation for lifelong learning',cat:'ai',icon:'\u{1F9E0}',ver:'0.7.0',size:24,diff:'Hard',featured:false,
   full:'Implements Elastic Weight Consolidation to prevent catastrophic forgetting when learning new tasks on-device.',
   events:['weight_consolidated','task_learned','fisher_updated'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'pagerank-influence',name:'PageRank Influence',desc:'Social dominance scoring in multi-person scenarios',cat:'ai',icon:'\u{1F451}',ver:'0.6.0',size:18,diff:'Medium',featured:false,
   full:'Applies PageRank-style influence scoring to multi-person interaction graphs derived from CSI motion patterns.',
   events:['influence_score','rank_changed','interaction_graph'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'micro-hnsw',name:'Micro HNSW',desc:'On-device WiFi fingerprinting index (11.8 KB footprint)',cat:'ai',icon:'\u{1F4CD}',ver:'1.0.0',size:12,diff:'Medium',featured:false,
   full:'Hierarchical Navigable Small World graph for on-device WiFi fingerprinting. Only 11.8 KB memory footprint.',
   events:['fingerprint_matched','location_estimate','index_updated'],hw:'ESP32-S3',input:'CSI fingerprint',repo:'cognitum-one/cogs'},
  {id:'spiking-tracker',name:'Spiking Tracker',desc:'Spiking neural network tracking with temporal coding',cat:'ai',icon:'\u{1F50C}',ver:'0.5.0',size:26,diff:'Hard',featured:false,
   full:'Implements spiking neural network for energy-efficient person tracking using temporal spike coding of CSI events.',
   events:['spike_event','track_updated','person_id','energy_saved'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'pattern-sequence',name:'Pattern Sequence',desc:'Routine/pattern detection via Longest Common Subsequence',cat:'ai',icon:'\u{1F504}',ver:'0.8.0',size:18,diff:'Medium',featured:false,
   full:'Detects recurring routines and behavioral patterns using Longest Common Subsequence analysis on event streams.',
   events:['pattern_detected','routine_match','sequence_score'],hw:'ESP32-S3',input:'CSI events',repo:'cognitum-one/cogs'},
  {id:'temporal-logic',name:'Temporal Logic Guard',desc:'LTL verification on continuous event streams',cat:'ai',icon:'\u{1F6E1}',ver:'0.6.0',size:20,diff:'Hard',featured:false,
   full:'Applies Linear Temporal Logic verification on event streams to enforce safety and liveness properties.',
   events:['property_violated','property_satisfied','guard_state'],hw:'ESP32-S3',input:'CSI events',repo:'cognitum-one/cogs'},
  {id:'goap-autonomy',name:'GOAP Autonomy',desc:'Goal-Oriented Action Planning for autonomous decisions',cat:'ai',icon:'\u{1F3AF}',ver:'0.5.0',size:30,diff:'Hard',featured:false,
   full:'Implements Goal-Oriented Action Planning for autonomous decision-making based on environmental state from CSI.',
   events:['goal_set','plan_generated','action_executed','goal_achieved'],hw:'ESP32-S3',input:'CSI state',repo:'cognitum-one/cogs'},

  // Developer Tools
  {id:'gesture',name:'Gesture',desc:'Core DTW gesture recognition engine with template management',cat:'developer',icon:'\u{1F528}',ver:'2.0.0',size:16,diff:'Easy',featured:false,
   full:'Core gesture recognition engine using Dynamic Time Warping. Provides template management, matching, and confidence scoring.',
   events:['gesture_match','confidence','template_id'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'coherence',name:'Coherence',desc:'Multi-subcarrier phase coherence analysis library',cat:'developer',icon:'\u{1F517}',ver:'1.5.0',size:14,diff:'Medium',featured:false,
   full:'Library for computing multi-subcarrier phase coherence. Foundation for environment quality assessment and signal gating.',
   events:['coherence_score','quality_report'],hw:'ESP32-S3',input:'CSI phase',repo:'cognitum-one/cogs'},
  {id:'adversarial',name:'Adversarial',desc:'Signal consistency and anomaly detection for CSI integrity',cat:'developer',icon:'\u{1F50D}',ver:'1.0.0',size:18,diff:'Medium',featured:false,
   full:'Detects signal consistency anomalies that may indicate adversarial interference, replay attacks, or hardware faults.',
   events:['anomaly_detected','consistency_score','integrity_alert'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'rag-local',name:'RVF',desc:'RVF container format utilities for data packaging',cat:'developer',icon:'\u{1F4E6}',ver:'1.3.0',size:12,diff:'Easy',featured:false,
   full:'Utilities for working with the RVF (RuVector Format) container format. Pack, unpack, validate, and stream RVF data.',
   events:['rvf_packed','rvf_unpacked','validation_result'],hw:'ESP32-S3',input:'RVF data',repo:'cognitum-one/cogs'},
  {id:'occupancy-zones',name:'Occupancy',desc:'Room occupancy estimation from presence and motion fusion',cat:'developer',icon:'\u{1F3E0}',ver:'1.8.0',size:14,diff:'Easy',featured:false,
   full:'Estimates room occupancy count by fusing presence detection and motion analysis data from CSI.',
   events:['occupancy_count','room_state','confidence'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'quantum-coherence',name:'Quantum Coherence',desc:'Quantum state model with Bloch sphere visualization',cat:'developer',icon:'\u{269B}',ver:'0.4.0',size:24,diff:'Hard',featured:false,
   full:'Models CSI signal states as quantum states on the Bloch sphere for novel analysis approaches. Research/experimental.',
   events:['state_vector','bloch_coords','coherence_length'],hw:'ESP32-S3',input:'CSI phase',repo:'cognitum-one/cogs'},
  {id:'interference-search',name:'Interference Search',desc:'Grover-inspired multi-hypothesis parallel search',cat:'developer',icon:'\u{1F50E}',ver:'0.3.0',size:20,diff:'Hard',featured:false,
   full:'Applies Grover-inspired amplitude amplification for parallel hypothesis testing on CSI feature spaces.',
   events:['hypothesis_found','search_iterations','amplitude'],hw:'ESP32-S3',input:'CSI features',repo:'cognitum-one/cogs'},
  {id:'psycho-symbolic',name:'Psycho-Symbolic',desc:'Knowledge graph reasoning with 14+ inference styles',cat:'developer',icon:'\u{1F9E9}',ver:'0.5.0',size:32,diff:'Hard',featured:false,
   full:'Knowledge graph reasoning engine supporting 14+ inference styles for complex environmental understanding.',
   events:['inference_result','graph_updated','reasoning_path'],hw:'ESP32-S3',input:'CSI events',repo:'cognitum-one/cogs'},
  {id:'self-healing-mesh',name:'Self-Healing Mesh',desc:'Multi-node ESP32 mesh resilience and auto-recovery',cat:'developer',icon:'\u{1F310}',ver:'1.0.0',size:22,diff:'Medium',featured:false,
   full:'Provides mesh networking resilience for multi-ESP32 deployments with automatic node recovery and route repair.',
   events:['node_joined','node_lost','route_repaired','mesh_health'],hw:'ESP32-S3 (multiple)',input:'CSI + mesh',repo:'cognitum-one/cogs'},

  // Swarm
  {id:'swarm-mesh-manager',name:'Swarm Mesh Manager',desc:'Discover, configure, and monitor seed mesh peers',cat:'swarm',icon:'\u{1F310}',ver:'1.0.0',size:12,diff:'Easy',featured:true,
   full:'Complete mesh management: auto-discover peers on the network, configure mesh passwords, monitor peer health, view sync status. Dashboard shows all seeds in your swarm.',
   events:['peer_discovered','peer_online','peer_offline','mesh_configured'],hw:'None (WiFi only)',input:'Network',repo:'cognitum-one/cogs'},
  {id:'swarm-delta-sync',name:'Swarm Delta Sync',desc:'Automatic bi-directional vector store sync across peers',cat:'swarm',icon:'\u{1F504}',ver:'1.0.0',size:8,diff:'Medium',featured:false,
   full:'Continuous delta sync between mesh peers. Only sends changed vectors since last sync epoch. Conflict resolution, bandwidth optimization, configurable sync interval.',
   events:['sync_started','sync_complete','conflict_resolved','vectors_synced'],hw:'None (WiFi only)',input:'Vector store',repo:'cognitum-one/cogs'},
  {id:'swarm-distributed-store',name:'Distributed Vector Store',desc:'Shard vectors across seeds with consistent hashing',cat:'swarm',icon:'\u{1F4CA}',ver:'1.0.0',size:14,diff:'Hard',featured:false,
   full:'Distributed vector store using consistent hashing. Query any seed, get results from all peers. Automatic shard rebalancing when seeds join/leave.',
   events:['shard_assigned','query_distributed','rebalance_started','rebalance_complete'],hw:'None (WiFi only)',input:'Vector store',repo:'cognitum-one/cogs'},
  {id:'swarm-cluster-monitor',name:'Cluster Health Monitor',desc:'Real-time dashboard of all seeds in the swarm',cat:'swarm',icon:'\u{1F4DF}',ver:'1.0.0',size:6,diff:'Easy',featured:false,
   full:'Monitor all seeds: uptime, vector count, CPU temperature, WiFi signal, disk usage, installed cogs. Alerts when a seed goes offline or exceeds thresholds.',
   events:['seed_online','seed_offline','threshold_exceeded','health_report'],hw:'None (WiFi only)',input:'Network',repo:'cognitum-one/cogs'},
  {id:'swarm-deploy',name:'Swarm Deploy',desc:'Install/uninstall cogs across all peers simultaneously',cat:'swarm',icon:'\u{1F680}',ver:'1.0.0',size:10,diff:'Medium',featured:false,
   full:'Deploy cogs to the entire swarm with one click. Staged rollout with health checks between batches. Rollback if any seed fails.',
   events:['deploy_started','seed_updated','deploy_complete','rollback_triggered'],hw:'None (WiFi only)',input:'Cog Store API',repo:'cognitum-one/cogs'},
  {id:'swarm-witness-federation',name:'Witness Chain Federation',desc:'Federate witness chains across seeds for distributed audit',cat:'swarm',icon:'\u{1F512}',ver:'1.0.0',size:12,diff:'Hard',featured:false,
   full:'Cross-seed witness chain attestation. Every mutation on any seed is witnessed by peers. Tamper detection across the entire swarm. Distributed audit trail.',
   events:['witness_federated','tamper_detected','chain_verified','attestation_complete'],hw:'None (WiFi only)',input:'Witness chain',repo:'cognitum-one/cogs'},
  {id:'swarm-load-balancer',name:'Swarm Load Balancer',desc:'Distribute queries across mesh peers by load and latency',cat:'swarm',icon:'\u{2696}',ver:'1.0.0',size:10,diff:'Medium',featured:false,
   full:'Smart query routing across mesh peers. Routes based on current CPU load, network latency, and vector count. Automatic failover if a seed goes down.',
   events:['query_routed','failover_triggered','load_rebalanced'],hw:'None (WiFi only)',input:'API queries',repo:'cognitum-one/cogs'},
  {id:'swarm-backup-restore',name:'Swarm Backup & Restore',desc:'Automatic redundant backup across 2+ seeds',cat:'swarm',icon:'\u{1F4BE}',ver:'1.0.0',size:8,diff:'Easy',featured:false,
   full:'Continuous backup of vector store to peer seeds. Configurable redundancy (2x, 3x). One-click restore from any peer. Never lose data even if a seed dies.',
   events:['backup_started','backup_complete','restore_initiated','restore_complete'],hw:'None (WiFi only)',input:'Vector store',repo:'cognitum-one/cogs'},
  {id:'swarm-consensus',name:'Swarm Consensus',desc:'Byzantine fault-tolerant consensus for critical operations',cat:'swarm',icon:'\u{1F91D}',ver:'1.0.0',size:16,diff:'Hard',featured:false,
   full:'Raft-based leader election with Byzantine fault tolerance. Quorum-based writes ensure consistency across the swarm. Split-brain protection.',
   events:['leader_elected','quorum_reached','write_committed','split_brain_detected'],hw:'None (WiFi only)',input:'Consensus protocol',repo:'cognitum-one/cogs'},
  {id:'swarm-edge-orchestrator',name:'Edge Orchestrator',desc:'Coordinate ESP32 nodes across the mesh',cat:'swarm',icon:'\u{1F3AF}',ver:'1.0.0',size:14,diff:'Hard',featured:false,
   full:'Assign ESP32 CSI nodes to seeds, balance CSI processing load, manage ESP32 firmware updates over-the-air across the entire mesh.',
   events:['node_assigned','load_balanced','firmware_updated','coverage_optimized'],hw:'ESP32-S3 (multiple)',input:'CSI nodes',repo:'cognitum-one/cogs'},
  {id:'swarm-mqtt-bridge',name:'MQTT Bridge',desc:'Bridge events between seeds via MQTT topic routing',cat:'swarm',icon:'\u{1F4E8}',ver:'1.0.0',size:6,diff:'Easy',featured:false,
   full:'Subscribe to events from any seed in the mesh. Topic-based routing and filtering. Bridge to external MQTT brokers for smart home integration.',
   events:['message_bridged','topic_subscribed','broker_connected'],hw:'None (WiFi only)',input:'Events',repo:'cognitum-one/cogs'},

  // Featured pseudo-entries (for scrollToCog)
  {id:'ruview-densepose',name:'RuView WiFi DensePose',desc:'See through walls with WiFi. 17-keypoint pose estimation, vital signs, no cameras.',cat:'research',icon:'\u{1F4E1}',ver:'2.0.0',size:48,diff:'Hard',featured:true,
   full:'Full-body 17-keypoint pose estimation through walls using WiFi CSI. Includes vital signs monitoring, activity recognition, and multi-person tracking. No cameras, no wearables, complete privacy preservation.',
   events:['pose_keypoints','vital_signs','activity','person_count','fall_detected'],hw:'ESP32-S3 (2+ recommended)',input:'CSI dense',repo:'cognitum-one/cogs'},
  {id:'neural-trader',name:'Neural Trader',desc:'Edge market analysis with temporal pattern recognition and signal fusion.',cat:'ai',icon:'\u{1F4C8}',ver:'1.5.0',size:36,diff:'Hard',featured:true,
   full:'On-device market analysis using temporal pattern recognition, multi-timeframe signal fusion, and anomaly-based trade signal generation.',
   events:['signal_generated','pattern_detected','anomaly_score','trade_recommendation'],hw:'ESP32-S3',input:'Market data stream',repo:'cognitum-one/cogs'},
  {id:'health-monitor',name:'Health Monitor',desc:'Contactless vital signs: breathing, heart rate, sleep apnea, fall detection.',cat:'health',icon:'\u{1F49A}',ver:'2.2.0',size:32,diff:'Medium',featured:true,
   full:'Comprehensive contactless health monitoring suite. Tracks breathing rate, heart rate, detects sleep apnea events, and provides fall detection with automatic alerting.',
   events:['breathing_rate','heart_rate','apnea_event','fall_detected','vital_alert'],hw:'ESP32-S3',input:'CSI vitals',repo:'cognitum-one/cogs'}
];

const CAT_META = {
  health:    {label:'Health',      cls:'cat-health',    iconCls:'icon-health'},
  security:  {label:'Security',    cls:'cat-security',  iconCls:'icon-security'},
  building:  {label:'Building',    cls:'cat-building',  iconCls:'icon-building'},
  retail:    {label:'Retail',      cls:'cat-retail',    iconCls:'icon-retail'},
  industrial:{label:'Industrial',  cls:'cat-industrial',iconCls:'icon-industrial'},
  research:  {label:'Research',    cls:'cat-research',  iconCls:'icon-research'},
  signal:    {label:'Signal',      cls:'cat-signal',    iconCls:'icon-signal'},
  ai:        {label:'AI',          cls:'cat-ai',        iconCls:'icon-ai'},
  developer: {label:'Developer',   cls:'cat-developer', iconCls:'icon-developer'},
  swarm:     {label:'Swarm',       cls:'cat-swarm',     iconCls:'icon-swarm', color:'rgba(167,139,250,0.15)', text:'#a78bfa'},
  network:   {label:'Network',     cls:'cat-network',   iconCls:'icon-network', color:'rgba(34,211,238,0.15)', text:'#22d3ee'}
};

// Full tab labels (used for the filter pills above the cog grid). Keep the
// order here so the tabs render in a stable sequence regardless of how new
// categories arrive via /api/v1/apps/available.
const CAT_TAB_LABELS = {
  health:'Health & Medical',
  security:'Security & Safety',
  building:'Smart Building',
  retail:'Retail & Hospitality',
  industrial:'Industrial',
  research:'Research & Exotic',
  signal:'Signal Intelligence',
  ai:'AI & Learning',
  developer:'Developer Tools',
  swarm:'Swarm',
  network:'Network'
};

const DIFF_ORDER = {Easy:0,Medium:1,Hard:2};

let currentCat = 'all';
let currentSearch = '';
let currentSort = 'featured';
let currentPage = 1;
let installedCogs = new Set();
let installingCogs = new Set();
let runningCogs = new Set();
let configCogId = null;
let hwWizardStep = 1;

// --- Config fields per category ---
const CONFIG_FIELDS = {
  health: [
    {key:'sensitivity',label:'Sensitivity',type:'select',options:['low','medium','high'],def:'medium'},
    {key:'alert_enabled',label:'Alerts Enabled',type:'toggle',def:true},
    {key:'threshold',label:'Threshold',type:'range',min:1,max:100,step:1,def:50},
    {key:'report_interval',label:'Report Interval (sec)',type:'range',min:10,max:600,step:10,def:60}
  ],
  security: [
    {key:'alert_level',label:'Alert Level',type:'range',min:1,max:5,step:1,def:3},
    {key:'zone_count',label:'Zone Count',type:'range',min:1,max:8,step:1,def:4},
    {key:'cooldown_seconds',label:'Cooldown (sec)',type:'range',min:10,max:300,step:10,def:60},
    {key:'armed',label:'Armed',type:'toggle',def:true}
  ],
  building: [
    {key:'occupancy_threshold',label:'Occupancy Threshold',type:'range',min:1,max:50,step:1,def:20},
    {key:'hvac_delay_minutes',label:'HVAC Delay (min)',type:'range',min:1,max:30,step:1,def:5},
    {key:'lighting_fade_seconds',label:'Lighting Fade (sec)',type:'range',min:5,max:60,step:5,def:15}
  ],
  retail: [
    {key:'queue_alert_threshold',label:'Queue Alert Threshold',type:'range',min:1,max:20,step:1,def:8},
    {key:'dwell_zone_grid',label:'Dwell Zone Grid',type:'select',options:['2x2','3x3','4x4'],def:'3x3'},
    {key:'flow_direction',label:'Flow Direction',type:'select',options:['in','out','both'],def:'both'}
  ],
  industrial: [
    {key:'proximity_meters',label:'Proximity (meters)',type:'range',min:1,max:10,step:1,def:3},
    {key:'compliance_mode',label:'Compliance Mode',type:'select',options:['osha','iso','custom'],def:'osha'},
    {key:'shift_hours',label:'Shift Hours',type:'select',options:['8','10','12'],def:'8'}
  ],
  research: [
    {key:'learning_rate',label:'Learning Rate',type:'range',min:0.001,max:0.1,step:0.001,def:0.01},
    {key:'export_interval',label:'Export Interval (sec)',type:'range',min:60,max:3600,step:60,def:300},
    {key:'model_complexity',label:'Model Complexity',type:'select',options:['simple','standard','complex'],def:'standard'}
  ],
  signal: [
    {key:'attention_heads',label:'Attention Heads',type:'select',options:['2','4','8'],def:'4'},
    {key:'compression_tiers',label:'Compression Tiers',type:'select',options:['2','3','4'],def:'3'},
    {key:'gate_threshold',label:'Gate Threshold',type:'range',min:0.1,max:0.9,step:0.05,def:0.5}
  ],
  ai: [
    {key:'learning_rate',label:'Learning Rate',type:'range',min:0.001,max:0.1,step:0.001,def:0.01},
    {key:'ewc_lambda',label:'EWC Lambda',type:'range',min:0.1,max:100,step:0.1,def:5},
    {key:'max_templates',label:'Max Templates',type:'range',min:10,max:1000,step:10,def:100}
  ],
  developer: [
    {key:'log_level',label:'Log Level',type:'select',options:['debug','info','warn','error'],def:'info'},
    {key:'benchmark_mode',label:'Benchmark Mode',type:'toggle',def:false},
    {key:'profiling',label:'Profiling',type:'toggle',def:false}
  ]
};

function getFilteredCogs() {
  let list = COGS.filter(c => {
    if (currentCat !== 'all' && c.cat !== currentCat) return false;
    if (currentSearch) {
      const q = currentSearch.toLowerCase();
      return c.name.toLowerCase().includes(q) || c.desc.toLowerCase().includes(q) || c.cat.includes(q);
    }
    return true;
  });

  list.sort((a, b) => {
    switch (currentSort) {
      case 'name': return a.name.localeCompare(b.name);
      case 'category': return a.cat.localeCompare(b.cat) || a.name.localeCompare(b.name);
      case 'difficulty': return (DIFF_ORDER[a.diff]||0) - (DIFF_ORDER[b.diff]||0) || a.name.localeCompare(b.name);
      case 'size': return a.size - b.size || a.name.localeCompare(b.name);
      default: // featured
        if (a.featured !== b.featured) return a.featured ? -1 : 1;
        return a.name.localeCompare(b.name);
    }
  });

  return list;
}

function renderCogs() {
  const allCogs = getFilteredCogs();
  const totalCogs = allCogs.length;
  const totalPages = Math.max(1, Math.ceil(totalCogs / COGS_PER_PAGE));
  if (currentPage > totalPages) currentPage = totalPages;
  const startIdx = (currentPage - 1) * COGS_PER_PAGE;
  const endIdx = Math.min(startIdx + COGS_PER_PAGE, totalCogs);
  const cogs = allCogs.slice(startIdx, endIdx);

  const grid = document.getElementById('cogGrid');
  const empty = document.getElementById('emptyState');
  const rcEl = document.getElementById('resultCount');
  if (rcEl) rcEl.textContent = totalCogs;

  // Update result info with pagination context
  const infoEl = document.getElementById('resultInfo');
  if (infoEl && totalCogs > 0) {
    infoEl.innerHTML = 'Showing <b>' + (startIdx+1) + '-' + endIdx + '</b> of <b>' + totalCogs + '</b> cogs';
  } else if (infoEl) {
    infoEl.innerHTML = 'Showing <b>0</b> cogs';
  }

  if (totalCogs === 0) {
    if (grid) grid.innerHTML = '';
    if (empty) empty.style.display = 'block';
    renderPagination(0, 0);
    return;
  }
  if (empty) empty.style.display = 'none';

  grid.innerHTML = cogs.map(c => {
    const cm = CAT_META[c.cat] || {};
    const isInstalled = installedCogs.has(c.id);
    const isInstalling = installingCogs.has(c.id);
    const isRunning = runningCogs.has(c.id);
    let btnHtml;
    if (isInstalling) {
      btnHtml = '<button class="btn btn-installing" disabled>Installing\u2026</button>';
    } else if (isInstalled && isRunning) {
      btnHtml = `<button class="btn" style="background:#0a2a1a;color:#00ff7f;border:1px solid #00ff7f44" onclick="stopCog('${c.id}')">Running \u25A0</button>`;
      btnHtml += `<button class="btn btn-gear" onclick="viewLogs('${c.id}')" title="Logs" style="font-size:10px">\uD83D\uDCCB</button>`;
      btnHtml += `<button class="btn btn-gear" onclick="openConfigModal('${c.id}')" title="Configure">\u2699</button>`;
      btnHtml += `<button class="btn btn-gear" onclick="uninstallCog('${c.id}')" title="Uninstall" style="color:var(--t3)">\u2715</button>`;
    } else if (isInstalled) {
      btnHtml = `<button class="btn btn-installed" onclick="startCog('${c.id}')">Start \u25B6</button>`;
      btnHtml += `<button class="btn btn-gear" onclick="openConfigModal('${c.id}')" title="Configure">\u2699</button>`;
      btnHtml += `<button class="btn btn-gear" onclick="uninstallCog('${c.id}')" title="Uninstall" style="color:var(--t3)">\u2715</button>`;
    } else {
      btnHtml = `<button class="btn btn-install" onclick="installCog('${c.id}')">Install</button>`;
    }

    return `<div class="cog-card${isInstalled?' installed':''}" id="cog-${c.id}" data-id="${c.id}">
      <div class="cog-header">
        <div class="cog-icon ${cm.iconCls||''}">${c.icon}</div>
        <div class="cog-title-wrap">
          <div class="cog-name">${c.name}${c.featured?' \u2B50':''}</div>
          <div class="cog-desc">${c.desc}</div>
        </div>
      </div>
      <div class="cog-meta">
        <span class="badge badge-cat ${cm.cls||''}">${cm.label||c.cat}</span>
        <span class="badge badge-ver">v${c.ver}</span>
        <span class="badge badge-size">${c.size} KB</span>
        <span class="badge badge-diff diff-${c.diff.toLowerCase()}">${c.diff}</span>
      </div>
      <div class="cog-actions">
        ${btnHtml}
        <button class="btn btn-details" onclick="toggleDetail('${c.id}')">Details</button>
        <span class="spacer"></span>
        ${isInstalled?'<span class="status-dot running" title="Running"></span>':''}
      </div>
      <div class="cog-detail" id="detail-${c.id}">
        <div class="detail-row"><span class="detail-label">Description</span><span class="detail-value">${c.full}</span></div>
        <div class="detail-row"><span class="detail-label">Events</span><span class="detail-value"><div class="detail-events">${c.events.map(e=>'<span class="event-tag">'+e+'</span>').join('')}</div></span></div>
        <div class="detail-row"><span class="detail-label">Hardware</span><span class="detail-value">${c.hw}</span></div>
        <div class="detail-row"><span class="detail-label">Input</span><span class="detail-value">${c.input}</span></div>
        <div class="detail-row"><span class="detail-label">Source</span><span class="detail-value"><a href="https://github.com/${c.repo}/tree/main/src/cogs/${c.id}" target="_blank">${c.repo}/src/cogs/${c.id}</a></span></div>
      </div>
    </div>`;
  }).join('');

  renderPagination(totalCogs, totalPages);
  // Update installed tab count
  var tic = document.getElementById('installedTabCount');
  if (tic) tic.textContent = installedCogs.size;
}

// --- Pagination ---
function renderPagination(totalCogs, totalPages) {
  const el = document.getElementById('pagination');
  if (totalPages <= 1) { el.innerHTML = ''; return; }

  let html = '';
  html += `<button class="page-btn" ${currentPage<=1?'disabled':''} onclick="goToPage(${currentPage-1})">&laquo;</button>`;

  const maxVisible = 7;
  let startP = Math.max(1, currentPage - Math.floor(maxVisible/2));
  let endP = Math.min(totalPages, startP + maxVisible - 1);
  if (endP - startP < maxVisible - 1) startP = Math.max(1, endP - maxVisible + 1);

  if (startP > 1) {
    html += `<button class="page-btn" onclick="goToPage(1)">1</button>`;
    if (startP > 2) html += `<span style="color:var(--t3);padding:0 4px">&hellip;</span>`;
  }
  for (let i = startP; i <= endP; i++) {
    html += `<button class="page-btn${i===currentPage?' active':''}" onclick="goToPage(${i})">${i}</button>`;
  }
  if (endP < totalPages) {
    if (endP < totalPages - 1) html += `<span style="color:var(--t3);padding:0 4px">&hellip;</span>`;
    html += `<button class="page-btn" onclick="goToPage(${totalPages})">${totalPages}</button>`;
  }

  html += `<button class="page-btn" ${currentPage>=totalPages?'disabled':''} onclick="goToPage(${currentPage+1})">&raquo;</button>`;
  el.innerHTML = html;
}

function goToPage(p) {
  currentPage = p;
  renderCogs();
  document.getElementById('cogGrid').scrollIntoView({behavior:'smooth',block:'start'});
}

// --- Installed Section ---
function renderInstalledSection() {
  const section = document.getElementById('installedSection');
  const list = document.getElementById('installedList');
  const count = document.getElementById('installedCount');

  if (installedCogs.size === 0) {
    section.style.display = 'none';
    return;
  }
  section.style.display = 'block';
  count.textContent = installedCogs.size;

  const items = [];
  installedCogs.forEach(id => {
    const cog = COGS.find(c => c.id === id);
    if (cog) items.push(cog);
  });

  list.innerHTML = items.map(c => {
    const cm = CAT_META[c.cat] || {};
    return `<div class="installed-item">
      <span class="installed-item-icon">${c.icon}</span>
      <div class="installed-item-info">
        <div class="installed-item-name">${c.name}</div>
        <div class="installed-item-cat">${cm.label||c.cat} &middot; v${c.ver}</div>
      </div>
      <div class="installed-item-actions">
        <span class="installed-item-status"><span class="status-dot running"></span> Running</span>
        <button class="btn btn-gear" onclick="openConfigModal('${c.id}')" title="Configure">\u2699</button>
        <button class="btn btn-installed" onclick="uninstallCog('${c.id}')" style="padding:4px 10px;font-size:10px">Uninstall</button>
      </div>
    </div>`;
  }).join('');
}

function toggleInstalledSection() {
  const list = document.getElementById('installedList');
  const toggle = document.getElementById('installedToggle');
  list.classList.toggle('collapsed');
  toggle.classList.toggle('collapsed');
}

function toggleDetail(id) {
  const el = document.getElementById('detail-' + id);
  if (el) el.classList.toggle('open');
}

function scrollToCog(id) {
  // Find which page the cog is on
  const allCogs = getFilteredCogs();
  const idx = allCogs.findIndex(c => c.id === id);
  if (idx >= 0) {
    const page = Math.floor(idx / COGS_PER_PAGE) + 1;
    if (page !== currentPage) {
      currentPage = page;
      renderCogs();
    }
  }
  setTimeout(() => {
    const el = document.getElementById('cog-' + id);
    if (el) {
      el.scrollIntoView({behavior:'smooth',block:'center'});
      el.style.borderColor = 'var(--cyan)';
      setTimeout(() => { el.style.borderColor = ''; }, 2000);
      const detail = document.getElementById('detail-' + id);
      if (detail && !detail.classList.contains('open')) detail.classList.add('open');
    }
  }, 100);
}

// Cog ids confirmed present in the cloud registry (populated by loadRegistry).
// Install attempts for ids NOT in this set are pre-empted client-side so we
// don't print spurious 'POST .../install 404' to the browser console for
// cogs whose binary isn't yet published.
const registryCogIds = new Set();

async function installCog(id) {
  if (installedCogs.has(id) || installingCogs.has(id)) return;

  // Pre-flight: only attempt install for cogs the cloud registry knows about.
  // Avoids the 404 + console noise for embedded entries whose binary hasn't
  // been published yet.
  if (registryCogIds.size > 0 && !registryCogIds.has(id)) {
    showToast('"' + id + '" is not in the cloud registry yet — try again later, or check the cog.toml id matches an entry in /api/v1/apps/available.', 'warn');
    return;
  }

  // Check WiFi before attempting install — cogs download from cloud
  try {
    const wifiRes = await fetch('/api/v1/wifi/status');
    const wifi = await wifiRes.json();
    if (!wifi.connected && !wifi.ip_address) {
      showToast('WiFi required to install cogs. Connect to WiFi first (Guide → WiFi section).', 'warn');
      return;
    }
  } catch(e) { /* offline — let install attempt and fail gracefully */ }

  installingCogs.add(id);
  renderCogs();
  updateFeaturedButtons();

  try {
    const res = await fetch('/api/v1/apps/install', {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({id: id})
    });
    const data = await res.json().catch(() => ({}));
    if (res.ok && data.binary !== false) {
      installedCogs.add(id);
      showToast('Installed: ' + id, 'ok');
    } else {
      // 404 from the seed = cog id not in registry or binary missing in GCS;
      // surface the structured error message rather than the WiFi default.
      let msg = data.error || ('Install failed (HTTP ' + res.status + ')');
      if (data.reason) msg += ' — ' + data.reason;
      showToast(msg, 'error');
      installingCogs.delete(id);
      renderCogs();
      updateFeaturedButtons();
      return;
    }
  } catch (e) {
    console.error('Install error:', e);
    showToast('Install failed: no network connection.', 'error');
  }
  installingCogs.delete(id);
  renderCogs();
  updateFeaturedButtons();
}

// Tiny toast helper — replaces alert() so the page is less jarring.
function showToast(msg, kind) {
  let host = document.getElementById('toastHost');
  if (!host) {
    host = document.createElement('div');
    host.id = 'toastHost';
    host.style.cssText = 'position:fixed;bottom:20px;right:20px;z-index:9999;display:flex;flex-direction:column;gap:8px;max-width:420px';
    document.body.appendChild(host);
  }
  const el = document.createElement('div');
  const colors = {
    ok: 'background:rgba(107,203,119,0.12);border:1px solid rgba(107,203,119,0.5);color:#9ce4a3',
    warn: 'background:rgba(212,165,116,0.12);border:1px solid rgba(212,165,116,0.5);color:#e6c896',
    error: 'background:rgba(224,96,96,0.12);border:1px solid rgba(224,96,96,0.5);color:#f0a4a4',
  };
  el.style.cssText = (colors[kind] || colors.ok) + ';padding:10px 14px;border-radius:8px;font-size:13px;line-height:1.4;box-shadow:0 4px 12px rgba(0,0,0,0.35);cursor:pointer';
  el.textContent = msg;
  el.onclick = () => el.remove();
  host.appendChild(el);
  setTimeout(() => el.remove(), kind === 'error' ? 9000 : 5000);
}

async function uninstallCog(id) {
  if (!installedCogs.has(id)) return;
  if (!confirm('Uninstall ' + id + '?')) return;
  try {
    const res = await fetch('/api/v1/apps/' + id, { method: 'DELETE' });
    if (res.ok) {
      installedCogs.delete(id);
    }
  } catch (e) {
    installedCogs.delete(id);
  }
  renderCogs();
  updateFeaturedButtons();
}

// --- Start / Stop / Logs ---
async function startCog(id) {
  try {
    const res = await fetch('/api/v1/apps/' + id + '/start', { method: 'POST' });
    const data = await res.json();
    if (data.status === 'started' || data.status === 'already_running') {
      runningCogs.add(id);
    } else if (data.error) {
      alert(data.error);
    }
  } catch(e) { console.error('Start error:', e); }
  renderCogs(); updateFeaturedButtons();
}

async function stopCog(id) {
  try {
    await fetch('/api/v1/apps/' + id + '/stop', { method: 'POST' });
    runningCogs.delete(id);
  } catch(e) { console.error('Stop error:', e); }
  renderCogs(); updateFeaturedButtons();
}

async function viewLogs(id) {
  try {
    const res = await fetch('/api/v1/apps/' + id + '/logs');
    const data = await res.json();
    const detail = document.getElementById('detail-' + id);
    if (detail) {
      detail.innerHTML = '<div style="padding:12px"><h4 style="color:var(--cyan);margin:0 0 4px;font-size:11px">Output</h4><pre style="background:#0a0a0a;border:1px solid var(--border);border-radius:6px;padding:8px;max-height:200px;overflow:auto;font-size:11px;color:var(--t2);white-space:pre-wrap">' +
        (data.output||[]).join('\n') +
        '</pre><h4 style="color:var(--amber);margin:8px 0 4px;font-size:11px">Errors</h4><pre style="background:#0a0a0a;border:1px solid var(--border);border-radius:6px;padding:8px;max-height:100px;overflow:auto;font-size:11px;color:var(--red);white-space:pre-wrap">' +
        (data.errors||[]).join('\n') +
        '</pre></div>';
      detail.classList.add('open');
    }
  } catch(e) { console.error('Logs error:', e); }
}

// --- Config Modal ---
// v1.2.1+: render fields from each cog's actual cog.toml [config] schema
// (now exposed as `cog.config: [{key,type,label,default,min,max,unit,...}]`
// in /api/v1/apps/available). Pre-populates current values from the live
// /api/v1/apps/{id}/config endpoint so operators see what's actually
// running, not category defaults.
// Track the schema currently rendered so saveConfig + restoreDefaults work.
let _currentSchema = null;
let _currentLive = {};

async function openConfigModal(id) {
  configCogId = id;
  const cog = COGS.find(c => c.id === id);
  if (!cog) return;

  document.getElementById('configModalTitle').innerHTML = '\u2699 Configure ' + cog.name;

  // Subtitle: short description + cog id + repo link
  const sub = document.getElementById('configModalSubtitle');
  if (sub) {
    const repoUrl = cog.repo ? `https://github.com/${cog.repo}/tree/main/src/cogs/${id}` : null;
    sub.innerHTML = `<span>${(cog.full || cog.desc || '').slice(0, 140)}</span>` +
      `<span style="float:right;font-family:var(--mono)">${id}</span>` +
      (repoUrl ? `<div style="margin-top:4px"><a href="${repoUrl}" target="_blank" style="color:var(--cyan);font-size:11px">View source on GitHub &rarr;</a></div>` : '');
  }

  const status = document.getElementById('configModalStatus');
  if (status) status.innerHTML = '';
  const body = document.getElementById('configModalBody');
  body.innerHTML = '<p style="color:var(--t2);font-size:13px">Loading current config\u2026</p>';
  document.getElementById('configModal').classList.add('open');

  // Use the per-cog schema if present in the registry; otherwise fall
  // back to the legacy category template so older registry copies keep
  // rendering something useful.
  const schemaFromRegistry = Array.isArray(cog.config) && cog.config.length > 0 ? cog.config : null;
  const legacyFields = (typeof CONFIG_FIELDS !== 'undefined' && CONFIG_FIELDS[cog.cat]) || [];

  // Fetch current live config to pre-populate values.
  let live = {};
  try {
    const res = await fetch('/api/v1/apps/' + id + '/config');
    if (res.ok) live = await res.json();
  } catch (e) { /* offline-tolerant */ }
  _currentLive = live;

  if (schemaFromRegistry) {
    _currentSchema = { kind: 'schema', fields: schemaFromRegistry };
    body.innerHTML = schemaFromRegistry.map(f => renderSchemaField(f, live)).join('') +
      `<p style="font-size:11px;color:var(--t3);margin-top:14px">${schemaFromRegistry.length} field${schemaFromRegistry.length===1?'':'s'} \u00b7 changes apply on next start of this cog. Use the &quot;Stop&quot; then &quot;Start&quot; tile actions, or call <code>seed.cogs.stop</code>+<code>seed.cogs.start</code> over MCP.</p>`;
  } else if (legacyFields.length > 0) {
    _currentSchema = { kind: 'legacy', fields: legacyFields };
    body.innerHTML = legacyFields.map(f => renderLegacyField(f, live)).join('');
  } else {
    _currentSchema = null;
    body.innerHTML = '<p style="color:var(--t2);font-size:13px">No configuration options available for this cog.</p>';
  }
}

function restoreDefaults() {
  if (!_currentSchema || !configCogId) return;
  const cog = COGS.find(c => c.id === configCogId);
  if (!cog) return;
  const status = document.getElementById('configModalStatus');
  // Re-render with empty live to fall back to schema defaults
  const body = document.getElementById('configModalBody');
  if (_currentSchema.kind === 'schema') {
    body.innerHTML = _currentSchema.fields.map(f => renderSchemaField(f, {})).join('') +
      `<p style="font-size:11px;color:var(--t3);margin-top:14px">${_currentSchema.fields.length} field${_currentSchema.fields.length===1?'':'s'} \u00b7 reset to defaults. Click Save to apply, or Cancel to discard.</p>`;
  } else {
    body.innerHTML = _currentSchema.fields.map(f => renderLegacyField(f, {})).join('');
  }
  if (status) status.innerHTML = '<span style="color:var(--cyan)">Defaults restored \u2014 review then Save.</span>';
}

// Render a real cog.toml [config.<key>] entry \u2014 supports type=integer,
// number/float, boolean, string with options[]. Shows current vs default,
// min/max badges, and inline help text.
function renderSchemaField(f, live) {
  const key = f.key;
  const label = f.label || key.replace(/_/g, ' ');
  const desc = f.description ? `<div class="cfg-desc" style="font-size:11px;color:var(--t3);margin-top:4px">${f.description}</div>` : '';
  const unit = f.unit ? `<span style="color:var(--t3);font-weight:400">&nbsp;(${f.unit})</span>` : '';
  const cur = (key in live) ? live[key] : f.default;
  const isModified = (key in live) && live[key] !== f.default;
  const modBadge = isModified ? ' <span style="color:var(--cyan);font-size:10px;font-weight:400">\u25cf modified</span>' : '';
  const keyBadge = `<span style="float:right;font-family:var(--mono);font-size:10px;color:var(--t3)">${key}</span>`;

  if (f.type === 'integer' || f.type === 'number' || f.type === 'float') {
    const min = (f.min !== undefined) ? f.min : (f.type === 'integer' ? 0 : 0);
    const max = (f.max !== undefined) ? f.max : (f.type === 'integer' ? 100 : 100);
    const step = f.step || (f.type === 'integer' ? 1 : 0.01);
    return `<div class="cfg-group">
      <label class="cfg-label">${label}${unit}${modBadge}${keyBadge}</label>
      <div class="cfg-range-wrap">
        <span style="font-size:10px;color:var(--t3);font-family:var(--mono);min-width:32px;text-align:right">${min}</span>
        <input class="cfg-range" type="range" data-key="${key}" data-type="${f.type}"
               min="${min}" max="${max}" step="${step}" value="${cur}"
               oninput="this.parentElement.querySelector('.cfg-range-val').textContent=this.value">
        <span style="font-size:10px;color:var(--t3);font-family:var(--mono);min-width:32px">${max}</span>
        <span class="cfg-range-val" style="min-width:64px">${cur}</span>
      </div>${desc}
      <div style="font-size:10px;color:var(--t3);margin-top:2px">default: ${f.default}${f.unit ? ' ' + f.unit : ''}</div>
    </div>`;
  }
  if (f.type === 'boolean' || f.type === 'bool' || f.type === 'toggle') {
    return `<div class="cfg-group">
      <div class="cfg-toggle-row">
        <label class="cfg-label" style="margin-bottom:0">${label}${modBadge}${keyBadge}</label>
        <label class="cfg-toggle"><input type="checkbox" data-key="${key}" data-type="boolean" ${cur?'checked':''}><span class="slider"></span></label>
      </div>${desc}
      <div style="font-size:10px;color:var(--t3);margin-top:2px">default: ${f.default ? 'on' : 'off'}</div>
    </div>`;
  }
  if (Array.isArray(f.options) && f.options.length) {
    return `<div class="cfg-group">
      <label class="cfg-label">${label}${modBadge}${keyBadge}</label>
      <select class="cfg-select" data-key="${key}" data-type="string">
        ${f.options.map(o => `<option value="${o}"${o===cur?' selected':''}>${o}</option>`).join('')}
      </select>${desc}
      <div style="font-size:10px;color:var(--t3);margin-top:2px">default: ${f.default}</div>
    </div>`;
  }
  // Default: free text
  return `<div class="cfg-group">
    <label class="cfg-label">${label}${unit}${modBadge}${keyBadge}</label>
    <input class="cfg-input" type="text" data-key="${key}" data-type="string" value="${cur===undefined?'':cur}">${desc}
    ${f.default !== undefined ? `<div style="font-size:10px;color:var(--t3);margin-top:2px">default: ${f.default}</div>` : ''}
  </div>`;
}

// Legacy CONFIG_FIELDS renderer (kept for cogs without a registry schema).
function renderLegacyField(f, live) {
  const cur = (f.key in live) ? live[f.key] : f.def;
  if (f.type === 'select') {
    return `<div class="cfg-group">
      <label class="cfg-label">${f.label}</label>
      <select class="cfg-select" data-key="${f.key}" data-type="string">
        ${f.options.map(o => `<option value="${o}"${o===cur?' selected':''}>${o}</option>`).join('')}
      </select>
    </div>`;
  }
  if (f.type === 'range') {
    return `<div class="cfg-group">
      <label class="cfg-label">${f.label}</label>
      <div class="cfg-range-wrap">
        <input class="cfg-range" type="range" data-key="${f.key}" data-type="number" min="${f.min}" max="${f.max}" step="${f.step}" value="${cur}" oninput="this.nextElementSibling.textContent=this.value">
        <span class="cfg-range-val">${cur}</span>
      </div>
    </div>`;
  }
  if (f.type === 'toggle') {
    return `<div class="cfg-group">
      <div class="cfg-toggle-row">
        <label class="cfg-label" style="margin-bottom:0">${f.label}</label>
        <label class="cfg-toggle"><input type="checkbox" data-key="${f.key}" data-type="boolean" ${cur?'checked':''}><span class="slider"></span></label>
      </div>
    </div>`;
  }
  return `<div class="cfg-group">
    <label class="cfg-label">${f.label}</label>
    <input class="cfg-input" type="text" data-key="${f.key}" data-type="string" value="${cur||''}">
  </div>`;
}

function closeConfigModal() {
  document.getElementById('configModal').classList.remove('open');
  configCogId = null;
}

async function saveConfig() {
  if (!configCogId) return;
  const body = document.getElementById('configModalBody');
  const status = document.getElementById('configModalStatus');
  const saveBtn = document.getElementById('configSaveBtn');
  const config = {};

  body.querySelectorAll('[data-key]').forEach(el => {
    const key = el.dataset.key;
    const t = el.dataset.type || el.type;
    if (el.type === 'checkbox' || t === 'boolean' || t === 'bool' || t === 'toggle') {
      config[key] = el.checked;
    } else if (t === 'integer') {
      config[key] = parseInt(el.value, 10);
    } else if (t === 'number' || t === 'float' || el.type === 'range') {
      config[key] = parseFloat(el.value);
    } else {
      config[key] = el.value;
    }
  });

  // Diff against the live values so the status line is meaningful.
  const diff = {};
  for (const k in config) if (config[k] !== _currentLive[k]) diff[k] = { from: _currentLive[k], to: config[k] };
  const changedCount = Object.keys(diff).length;

  if (saveBtn) { saveBtn.disabled = true; saveBtn.textContent = 'Saving…'; }
  if (status) status.innerHTML = `<span style="color:var(--t2)">Saving ${changedCount} change${changedCount===1?'':'s'}…</span>`;

  try {
    const res = await fetch('/api/v1/apps/' + configCogId + '/config', {
      method: 'PUT',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify(config)
    });
    const text = await res.text();
    if (res.ok) {
      _currentLive = config;
      if (status) status.innerHTML = `<span style="color:var(--ok,#3fb950)">✓ Saved · ${changedCount} change${changedCount===1?'':'s'} applied (will take effect on next start)</span>`;
      console.log('[CogStore] Config saved for', configCogId, config);
      setTimeout(() => closeConfigModal(), 1100);
    } else {
      if (status) status.innerHTML = `<span style="color:var(--bad,#f85149)">✗ Save failed (${res.status}): ${text.slice(0, 200)}</span>`;
      console.error('[CogStore] Config save failed:', text);
    }
  } catch (e) {
    if (status) status.innerHTML = `<span style="color:var(--bad,#f85149)">✗ Network error: ${e.message}</span>`;
    console.log('[CogStore] Config save error (offline?):', configCogId, config, e);
  } finally {
    if (saveBtn) { saveBtn.disabled = false; saveBtn.textContent = 'Save Configuration'; }
  }
}

// --- Hardware Setup Modal ---
function openHwModal() {
  hwWizardStep = 1;
  updateHwWizard();
  document.getElementById('hwModal').classList.add('open');
}

function closeHwModal() {
  document.getElementById('hwModal').classList.remove('open');
}

const HW_MAX_STEP = 5;
function hwWizardNav(dir) {
  hwWizardStep = Math.max(1, Math.min(HW_MAX_STEP, hwWizardStep + dir));
  updateHwWizard();
}
function hwWizardJump(n) {
  hwWizardStep = Math.max(1, Math.min(HW_MAX_STEP, n));
  updateHwWizard();
}

function updateHwWizard() {
  document.querySelectorAll('#hwModal .wizard-step').forEach(s => {
    const step = parseInt(s.dataset.step);
    s.classList.remove('active','done');
    if (step === hwWizardStep) s.classList.add('active');
    else if (step < hwWizardStep) s.classList.add('done');
  });
  document.querySelectorAll('#hwWizardContent .step-panel').forEach(p => {
    p.classList.toggle('active', parseInt(p.dataset.step) === hwWizardStep);
  });
  document.getElementById('hwPrevBtn').disabled = hwWizardStep <= 1;
  const nextBtn = document.getElementById('hwNextBtn');
  if (hwWizardStep >= HW_MAX_STEP) {
    nextBtn.textContent = 'Done';
    nextBtn.onclick = function() { closeHwModal(); };
  } else {
    nextBtn.textContent = 'Next';
    nextBtn.onclick = function() { hwWizardNav(1); };
  }
}

// Wizard step indicator click-to-jump + OS tab switching (delegated)
document.addEventListener('click', function(e){
  const stepEl = e.target.closest && e.target.closest('#hwModal .wizard-step');
  if (stepEl && stepEl.dataset.step) {
    e.preventDefault();
    hwWizardJump(parseInt(stepEl.dataset.step));
    return;
  }
  const tab = e.target.closest && e.target.closest('.os-tab');
  if (tab) {
    e.preventDefault();
    const group = tab.parentElement;
    const os = tab.dataset.os;
    if (!os) return;
    group.querySelectorAll('.os-tab').forEach(t => t.classList.toggle('active', t === tab));
    // Toggle sibling .os-panel containers
    let sib = group.nextElementSibling;
    while (sib && sib.classList.contains('os-panel')) {
      sib.classList.toggle('active', sib.dataset.os === os);
      sib = sib.nextElementSibling;
    }
  }
});

async function verifyHwConnection() {
  const statusEl = document.getElementById('hwVerifyStatus');
  statusEl.innerHTML = '<div class="verify-status" style="background:var(--cyan-d);color:var(--cyan);border:1px solid rgba(78,205,196,0.3)">Checking connection…</div>';

  // Probe two endpoints in parallel: CSI nodes (registered ESP32s) and the
  // live sensor stream (any source, including esp32-uart bridge for dev).
  const [nodesRes, streamRes] = await Promise.all([
    fetch('/api/v1/csi/nodes').catch(() => null),
    fetch('/api/v1/sensor/stream').catch(() => null),
  ]);

  let nodeCount = 0, nodeList = [];
  if (nodesRes && nodesRes.ok) {
    try {
      const data = await nodesRes.json();
      nodeList = data.nodes || (Array.isArray(data) ? data : []);
      nodeCount = nodeList.length;
    } catch {}
  }

  let frame = null;
  if (streamRes && streamRes.ok) {
    try { frame = await streamRes.json(); } catch {}
  }

  const sampleCount = (frame && (frame.sample_count || (frame.samples || []).length)) || 0;
  const sampleRate = frame && frame.sample_rate_hz;
  const source = frame && frame.samples && frame.samples[0] && frame.samples[0].sensor;

  if (nodeCount > 0 || (frame && frame.healthy && sampleCount > 0)) {
    let msg = '<div class="verify-status verify-ok"><b>Connected.</b><br>';
    if (nodeCount > 0) {
      msg += `${nodeCount} ESP32 node${nodeCount===1?'':'s'} registered`;
      if (nodeList[0] && nodeList[0].id) msg += ` &middot; first id: <code>${nodeList[0].id}</code>`;
      msg += '.<br>';
    }
    if (sampleCount > 0) {
      msg += `Sensor stream healthy &middot; ${sampleCount} sample${sampleCount===1?'':'s'}/frame`;
      if (sampleRate) msg += ` @ ${sampleRate} Hz`;
      if (source) msg += ` &middot; source: <code>${source}</code>`;
      if (source === 'synthetic') msg += '<br><span style="color:var(--amber)">No ESP32 detected — falling back to synthetic. Plug in the board, or run the UART→UDP bridge.</span>';
    }
    msg += '</div>';
    statusEl.innerHTML = msg;
  } else if (frame && !frame.healthy) {
    statusEl.innerHTML = '<div class="verify-status verify-fail">Sensor stream returned but reports unhealthy. Check the seed logs for sensor errors.</div>';
  } else if (!nodesRes && !streamRes) {
    statusEl.innerHTML = '<div class="verify-status verify-fail">Connection failed. Ensure the seed is reachable at <code>http://169.254.42.1</code>.</div>';
  } else {
    statusEl.innerHTML = '<div class="verify-status verify-fail">No ESP32 nodes registered and no sensor frames detected. Confirm flash succeeded and the board is connected (USB or via the UART→UDP bridge).</div>';
  }
}

// Check installed apps on load (with cache busting)
async function checkInstalled() {
  try {
    const res = await fetch('/api/v1/apps?v=' + Date.now());
    if (res.ok) {
      const data = await res.json();
      installedCogs.clear();
      runningCogs.clear();
      (data.installed || []).forEach(app => {
        let parsed = typeof app === 'string' ? (() => { try { return JSON.parse(app); } catch(e) { return {id:app}; } })() : app;
        if (parsed.id) {
          installedCogs.add(parsed.id);
          if (parsed.running) runningCogs.add(parsed.id);
        }
      });
      console.log('[CogStore] Installed:', installedCogs.size, 'Running:', runningCogs.size);
      renderCogs();
      updateFeaturedButtons();
    }
  } catch(e) { console.log('[CogStore] checkInstalled error:', e); }
}
// Auto-refresh status every 10s
setInterval(checkInstalled, 10000);

function updateFeaturedButtons() {
  ['ruview-densepose', 'neural-trader', 'health-monitor'].forEach(id => {
    const btn = document.getElementById('feat-' + id);
    if (!btn) return;
    // Find or create configure button next to featured install button
    let cfgBtn = document.getElementById('feat-cfg-' + id);
    const actionsDiv = btn.parentElement;

    if (installedCogs.has(id)) {
      btn.className = 'btn btn-installed';
      btn.textContent = 'Installed \u2715';
      btn.onclick = function() { uninstallCog(id); };
      if (!cfgBtn) {
        cfgBtn = document.createElement('button');
        cfgBtn.id = 'feat-cfg-' + id;
        cfgBtn.className = 'btn btn-gear';
        cfgBtn.title = 'Configure';
        cfgBtn.textContent = '\u2699';
        actionsDiv.insertBefore(cfgBtn, actionsDiv.children[1]);
      }
      cfgBtn.onclick = function() { openConfigModal(id); };
      cfgBtn.style.display = '';
    } else {
      btn.className = 'btn btn-install';
      btn.textContent = 'Install';
      btn.onclick = function() { installCog(id); };
      if (cfgBtn) cfgBtn.style.display = 'none';
    }

    if (installingCogs.has(id)) {
      btn.className = 'btn btn-installing';
      btn.textContent = 'Installing\u2026';
      btn.disabled = true;
      btn.onclick = null;
    } else {
      btn.disabled = false;
    }
  });
}

// Close modals on overlay click
document.getElementById('configModal').addEventListener('click', function(e) {
  if (e.target === this) closeConfigModal();
});
document.getElementById('hwModal').addEventListener('click', function(e) {
  if (e.target === this) closeHwModal();
});

// Event Listeners
document.getElementById('searchInput').addEventListener('input', function(e) {
  currentSearch = e.target.value.trim();
  currentPage = 1;
  renderCogs();
});

document.getElementById('sortSelect').addEventListener('change', function(e) {
  currentSort = e.target.value;
  currentPage = 1;
  renderCogs();
});

document.getElementById('catTabs').addEventListener('click', function(e) {
  const tab = e.target.closest('.cat-tab');
  if (!tab) return;
  document.querySelectorAll('.cat-tab').forEach(t => t.classList.remove('active'));
  tab.classList.add('active');
  currentCat = tab.dataset.cat;
  currentPage = 1;
  renderCogs();
});

// View switching
let currentView = 'available';

function switchView(view) {
  currentView = view;
  document.querySelectorAll('.view-tab').forEach(t => t.classList.toggle('active', t.dataset.view === view));
  document.getElementById('availableView').style.display = view === 'available' ? '' : 'none';
  document.getElementById('installedView').style.display = view === 'installed' ? '' : 'none';
  if (view === 'installed') renderInstalledView();
}

function renderInstalledView() {
  const grid = document.getElementById('installedViewGrid');
  const empty = document.getElementById('installedEmpty');
  const ids = [...installedCogs];

  // Update tab count
  const countEl = document.getElementById('installedTabCount');
  if (countEl) countEl.textContent = ids.length;

  if (ids.length === 0) {
    grid.innerHTML = '';
    empty.style.display = 'block';
    return;
  }
  empty.style.display = 'none';

  // Group by category
  const grouped = {};
  ids.forEach(id => {
    let cog = COGS.find(c => c.id === id);
    if (!cog) {
      // Create fallback entry for installed cogs not in registry
      cog = {id, name: id.replace(/-/g,' ').replace(/\b\w/g,c=>c.toUpperCase()), desc:'Installed cog', cat:'developer', icon:'\u{1F4E6}', ver:'1.0.0', size:388, diff:'Medium', featured:false, full:'', events:[], hw:'ESP32-S3', input:'CSI', repo:'cognitum-one/cogs'};
      COGS.push(cog); // Add so card grid also shows it
    }
    const cat = cog.cat || 'other';
    if (!grouped[cat]) grouped[cat] = [];
    grouped[cat].push(cog);
  });

  let html = '<div class="select-all-bar"><label><input type="checkbox" id="selectAllCogs" onchange="toggleSelectAll(this)"> Select all (' + ids.length + ')</label><button class="btn-uninstall-selected" id="uninstallSelectedBtn" onclick="uninstallSelected()">Uninstall Selected</button></div>';

  const catNames = {health:'Health & Medical',security:'Security & Safety',building:'Smart Building',retail:'Retail & Hospitality',industrial:'Industrial',research:'Research & Exotic',signal:'Signal Intelligence',ai:'AI & Learning',developer:'Developer Tools',swarm:'Swarm',network:'Network'};

  Object.keys(grouped).sort().forEach(cat => {
    const cm = CAT_META[cat] || {};
    html += '<div style="font-size:12px;font-weight:600;color:var(--t3);text-transform:uppercase;letter-spacing:1px;padding:16px 0 8px">' + (catNames[cat]||cat) + ' (' + grouped[cat].length + ')</div>';
    grouped[cat].forEach(c => {
      html += '<div class="installed-view-item" data-id="' + c.id + '">' +
        '<input type="checkbox" class="cog-select" data-id="' + c.id + '" onchange="updateSelectCount()" style="accent-color:var(--cyan)">' +
        '<div class="installed-view-icon ' + (cm.iconCls||'') + '">' + c.icon + '</div>' +
        '<div class="installed-view-info">' +
          '<div class="installed-view-name">' + c.name + '</div>' +
          '<div class="installed-view-desc">' + c.desc + '</div>' +
          '<div class="installed-view-meta">' +
            '<span class="badge" style="background:' + (cm.color||'var(--cyan-d)') + ';color:' + (cm.text||'var(--cyan)') + '">' + (cm.label||cat) + '</span>' +
            '<span class="badge">v' + c.ver + '</span>' +
            '<span class="badge">' + c.size + ' KB</span>' +
          '</div>' +
        '</div>' +
        '<div class="installed-view-actions">' +
          (runningCogs.has(c.id)
            ? '<button class="btn" style="background:#0a2a1a;color:#00ff7f;border:1px solid #00ff7f44;font-size:11px;padding:4px 10px" onclick="stopCog(\'' + c.id + '\');setTimeout(renderInstalledView,500)">Running &#9632;</button>'
            : '<button class="btn btn-install" style="font-size:11px;padding:4px 10px" onclick="startCog(\'' + c.id + '\');setTimeout(renderInstalledView,500)">Start &#9654;</button>') +
          '<button class="btn-configure" style="font-size:11px" onclick="viewLogs(\'' + c.id + '\')">Logs</button>' +
          '<button class="btn-configure" onclick="openConfigModal(\'' + c.id + '\')">&#9881; Configure</button>' +
          '<button class="btn-uninstall" onclick="uninstallCog(\'' + c.id + '\');renderInstalledView()">Uninstall</button>' +
        '</div>' +
      '</div>';
    });
  });
  grid.innerHTML = html;
}

function toggleSelectAll(cb) {
  document.querySelectorAll('.cog-select').forEach(c => c.checked = cb.checked);
  updateSelectCount();
}

function updateSelectCount() {
  const selected = document.querySelectorAll('.cog-select:checked');
  const btn = document.getElementById('uninstallSelectedBtn');
  if (btn) {
    btn.style.display = selected.length > 0 ? '' : 'none';
    btn.textContent = 'Uninstall Selected (' + selected.length + ')';
  }
}

async function uninstallSelected() {
  const selected = [...document.querySelectorAll('.cog-select:checked')].map(c => c.dataset.id);
  if (!confirm('Uninstall ' + selected.length + ' cogs?')) return;
  for (const id of selected) {
    await fetch('/api/v1/apps/' + id, { method: 'DELETE' });
    installedCogs.delete(id);
  }
  renderInstalledView();
  renderCogs();
  updateFeaturedButtons();
}

// Load live registry from API and merge with embedded COGS. Always
// backfill the `config` schema from the registry onto every COGS entry
// (the embedded fallback list doesn't carry [config] schemas) so the
// improved Configure modal renders schema-driven fields for every cog.
async function loadRegistry() {
  try {
    const res = await fetch('/api/v1/apps/available');
    if (!res.ok) return;
    const data = await res.json();
    const registry = data.cogs || [];
    if (registry.length === 0) return;

    const existing = new Map(COGS.map(c => [c.id, c]));
    let added = 0, backfilled = 0;
    registry.forEach(r => {
      if (r.id) registryCogIds.add(r.id);
      if (existing.has(r.id)) {
        // Backfill schema + version if missing
        const c = existing.get(r.id);
        if (!c.config && Array.isArray(r.config) && r.config.length) { c.config = r.config; backfilled++; }
        if (!c.ver && r.version) c.ver = r.version;
        // Always normalize repo to the canonical org
        c.repo = 'cognitum-one/cogs';
      } else {
        COGS.push({
          id: r.id,
          name: r.name || r.id,
          desc: r.description || '',
          cat: r.category || 'developer',
          icon: r.description ? r.description.charAt(0) : '\u{1F4E6}',
          ver: r.version || '1.0.0',
          size: r.size_kb || 0,
          diff: r.difficulty ? r.difficulty.charAt(0).toUpperCase() + r.difficulty.slice(1) : 'Medium',
          featured: r.featured || false,
          full: r.description || '',
          events: [],
          hw: 'ESP32-S3',
          input: 'CSI sensor stream',
          repo: 'cognitum-one/cogs',
          config: Array.isArray(r.config) ? r.config : undefined
        });
        added++;
      }
    });
    if (added > 0 || backfilled > 0) {
      console.log('[CogStore] Registry merge:', added, 'added,', backfilled, 'backfilled. Total:', COGS.length);
      renderCogs();
    }
    // Always rebuild category tabs from the live registry — even if no new
    // cogs were added, the static HTML may have stale counts or be missing
    // a category that was added since the gold image was built.
    rebuildCategoryTabs();
  } catch(e) { console.log('[CogStore] Registry fetch error (using embedded list):', e); }
}

// Rebuild the filter pills (#catTabs) from the current COGS list. The static
// HTML in <body> shipped a hardcoded snapshot of categories+counts that goes
// stale as the registry grows (v0.22.4 shipped with "All 66" and no Network
// pill while the live registry already had 105+ cogs and a network category).
// Called after the initial render and again after loadRegistry() merges in
// any cogs not in the embedded list. Click is event-delegated on #catTabs so
// replacing innerHTML preserves wiring.
function rebuildCategoryTabs() {
  const tabsEl = document.getElementById('catTabs');
  if (!tabsEl) return;
  const counts = {};
  COGS.forEach(c => {
    const cat = c.cat || 'other';
    counts[cat] = (counts[cat] || 0) + 1;
  });
  // Order: defined categories first (per CAT_TAB_LABELS) then any unknown
  // categories that may have appeared in the live registry.
  const known = Object.keys(CAT_TAB_LABELS);
  const unknown = Object.keys(counts).filter(k => !known.includes(k)).sort();
  const ordered = known.filter(k => counts[k]).concat(unknown);
  let html = '<div class="cat-tab' + (currentCat === 'all' ? ' active' : '') + '" data-cat="all">All <span class="tab-count">' + COGS.length + '</span></div>';
  ordered.forEach(cat => {
    const label = CAT_TAB_LABELS[cat] || (cat.charAt(0).toUpperCase() + cat.slice(1));
    const isActive = currentCat === cat;
    html += '<div class="cat-tab' + (isActive ? ' active' : '') + '" data-cat="' + cat + '">' + label + ' <span class="tab-count">' + counts[cat] + '</span></div>';
  });
  tabsEl.innerHTML = html;
}

// Init
renderCogs();
rebuildCategoryTabs();
loadRegistry();
checkInstalled();
