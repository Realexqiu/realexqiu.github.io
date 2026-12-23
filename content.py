# ---------------------------------------------------------------
# All site content lives here. Edit this file, then run:
#     python3 build.py
# ---------------------------------------------------------------

SITE = {
    "name": "Alex Qiu",
    "photo": "headshot.jpg",
    "tagline": "Robotics and machine learning engineer working on robot learning, "
               "manipulation, and embodied AI.",
    "bio": "",
    "email": "aqiu218@gmail.com",
    "links": {
        "Google Scholar": "https://scholar.google.com/citations?user=Ijl_FzoAAAAJ&hl=en",
        "LinkedIn": "https://www.linkedin.com/in/alexqiu34/",
        "GitHub": "https://github.com/Realexqiu",
    },
}

EDUCATION = [
    {"school": "Stanford University", "detail": "M.S., Mechanical Engineering",
     "period": "2024 – 2026", "where": "Stanford, CA"},
    {"school": "Georgia Institute of Technology",
     "detail": "B.S., Mechanical Engineering &middot; minor in Computing and Intelligence &middot; GPA 3.95/4.0",
     "period": "2020 – 2024", "where": "Atlanta, GA"},
]

EXPERIENCE = [
    {"role": "Member of Technical Staff", "org": "Foundation",
     "period": "Jul 2026 – Present", "where": "San Francisco, CA"},
    {"role": "Robot Software Intern", "org": "Proception AI",
     "period": "Mar – Jun 2026", "where": "Palo Alto, CA"},
    {"role": "Robotics MS Researcher", "org": "Stanford ARMLab",
     "period": "Sep 2024 – Jun 2026", "where": "Stanford, CA"},
    {"role": "Robot Learning Intern", "org": "WorldEngine AI",
     "period": "Jun – Sep 2025", "where": "Santa Clara, CA"},
    {"role": "Course Assistant, ME 314 Robotic Dexterity", "org": "Stanford University",
     "period": "Apr – Jun 2025", "where": "Stanford, CA"},
    {"role": "Robotics Perception Research Intern", "org": "Georgia Tech Research Institute",
     "period": "Feb – May 2024", "where": "Atlanta, GA"},
    {"role": "Undergraduate Researcher", "org": "Georgia Tech Research Institute",
     "period": "Jan 2022 – 2024", "where": "Atlanta, GA"},
]

PUBLICATIONS = [
    {"title": "DexFruit: Dexterous Manipulation and Gaussian Splatting Inspection of Fruit",
     "venue": "IEEE Robotics and Automation Letters (RA-L)", "year": "2025",
     "authors": "Aiden Swann*, <strong>Alex Qiu*</strong>, Matthew Strong, Angelina Zhang, "
                "Samuel Morstein, Kai Rayle, Monroe Kennedy III",
     "note": "* equal contribution",
     "links": {"Paper": "https://arxiv.org/pdf/2508.07118",
               "Project site": "https://dex-fruit.github.io/"}},
    {"title": "Towards Closing the Loop in Robotic Pollination for Indoor Farming "
              "via Autonomous Microscopic Inspection",
     "venue": "IEEE International Conference on Robotics and Automation (ICRA)", "year": "2025",
     "authors": "Chuizheng Kong, <strong>Alex Qiu</strong>, Idris Wibowo, Marvin Ren, "
                "Aishik Dhori, Kai-Shu Ling, Ai-Ping Hu, Shreyas Kousik",
     "links": {"Paper": "https://ieeexplore.ieee.org/document/11127933"}},
    {"title": "Compliant Robotic Gripper with Integrated Ripeness Sensing for Blackberry Harvesting",
     "venue": "IEEE International Conference on Robotics and Automation (ICRA)", "year": "2024",
     "authors": "Arvyn De, Divyam Kumar, Ian Kwuan, <strong>Alex Qiu</strong>, Ai-Ping Hu",
     "links": {"Paper": "https://ieeexplore.ieee.org/document/10610991"}},
    {"title": "Tendon-Driven Soft Robotic Gripper with Integrated Ripeness Sensing "
              "for Blackberry Harvesting",
     "venue": "IEEE International Conference on Robotics and Automation (ICRA)", "year": "2023",
     "authors": "<strong>Alex Qiu</strong>, Claire Young, Anthony L. Gunderman, "
                "Milad Azizkhani, Yue Chen, Ai-Ping Hu",
     "links": {"Paper": "https://ieeexplore.ieee.org/document/10160893"}},
]

AWARDS = [
    {"name": "Richard K. Whitehead Jr. Memorial Award", "year": "2024",
     "detail": "Woodruff School of Mechanical Engineering, Georgia Tech &mdash; "
               "for outstanding senior mechanical engineers."},
    {"name": "2nd place, Create-X Capstone", "year": "2024",
     "detail": "Honorable mention at the Georgia Tech Capstone Expo."},
    {"name": "Dean&rsquo;s List", "year": "2020 – 2024", "detail": "All semesters."},
]

SKILLS = [
    ("Robot learning", "Imitation learning, diffusion policy, ACT, vision-language-action "
                       "models, PyTorch, multimodal learning, 3D Gaussian Splatting"),
    ("Robotics software", "ROS2, MoveIt2, Gazebo, robot control, teleoperation, "
                          "calibration, data-collection pipelines"),
    ("Hardware", "Dexterous manipulation, tactile sensing, SolidWorks, Onshape, "
                 "Fusion 360, FEA, electromechanical prototyping"),
    ("Fabrication", "FDM and SLA 3D printing, rapid prototyping, machine shop, Python, MATLAB"),
]


# ---------------------------------------------------------------
# PROJECTS — order here is the order on the page.
# "featured": True puts it in the top grid on the homepage.
# Sections take simple HTML: <p>, <ul><li>, <strong>, <a href>.
# ---------------------------------------------------------------

PROJECTS = [
{
    "slug": "foundation",
    "title": "VLA Policies for Full-Size Humanoid Loco-Manipulation",
    "short": "Trained and deployed Vision-Language-Action policies on full-size humanoid robots "
             "for real-world industrial manipulation and autonomous navigation-to-manipulation workflows.",
    "period": "Jul 2026 – Present",
    "org": "Foundation",
    "tags": ["Humanoids", "VLA models", "Loco-manipulation", "Edge inference"],
    "featured": True,
    "thumb": "foundation-logo.png",
    "thumb_logo": True,
    "images": [],
    "bento": [
        {
            "type": "youtube",
            "src": "XBhmupXELX0",
            "start": 68,
            "end": 75,
            "poster": "foundation-clip-1.jpg",
            "span": "span-6",
            "media_class": "ratio-16x9",
            "label": "MRE Pick-and-Place (1:08–1:15)",
            "caption": "Phantom MK1 grasping and placing an MRE pouch into a field crate on the workstation.",
        },
        {
            "type": "youtube",
            "src": "XBhmupXELX0",
            "start": 118,
            "end": 130,
            "poster": "foundation-clip-2.jpg",
            "span": "span-6",
            "media_class": "ratio-16x9",
            "label": "Ego MRE Packing &amp; Crate Manipulation (1:58–2:10)",
            "caption": "Live Cortex VLA policies on Phantom MK1: egocentric MRE pick-and-place followed by autonomous field crate manipulation.",
        },
    ],
    "links": {
        "Foundation": "https://foundation.bot/",
        "Release Video (YouTube)": "https://www.youtube.com/watch?v=XBhmupXELX0",
    },
    "sections": [
        ("Overview", """
<ul>
<li>Trained and deployed Vision-Language-Action (VLA) policies on full-size humanoid robots for
real-world industrial manipulation and loco-manipulation tasks.</li>
<li>Integrated autonomous navigation and workstation alignment with VLA policies, enabling
humanoid robots to autonomously transition from locomotion to manipulation.</li>
<li>Owned the end-to-end robot learning pipeline, from teleoperated data collection and VLA
fine-tuning to real-time edge inference and on-robot evaluation.</li>
</ul>"""),
    ],
},
{
    "slug": "dexfruit",
    "title": "DexFruit: Dexterous Manipulation and Gaussian Splatting Inspection of Fruit",
    "short": "A visuo-tactile diffusion policy for handling soft fruit, paired with "
             "FruitSplat &mdash; a 3D Gaussian Splatting method that quantifies bruising.",
    "period": "Fall 2024 – Summer 2025",
    "org": "Stanford ARMLab",
    "tags": ["Imitation learning", "Tactile sensing", "3D Gaussian Splatting", "RA-L 2025"],
    "featured": True,
    "thumb_contain": True,
    "thumb_bg": "#000000",
    "images": [("dexfruit-1.jpg", "Fruit manipulation with tactile feedback, and bruise "
                                  "detection rendered in 3D Gaussian Splatting.")],
    "links": {"Project site": "https://dex-fruit.github.io/",
              "Paper (arXiv)": "https://arxiv.org/pdf/2508.07118"},
    "sections": [
        ("Goal", "<p>Build a framework for autonomously handling soft fruit and then "
                 "inspecting the damage that handling causes &mdash; closing the loop between "
                 "how a robot grasps and what that grasp costs in produce quality.</p>"),
        ("FruitSplat", """
<p>A custom <a href="https://docs.nerf.studio/">nerfstudio</a> splatfacto extension that bakes
strawberry and bruise detection directly into the splatting pipeline.</p>
<ul>
<li>Added strawberry and bruise scalar probabilities (0&ndash;1) to the learned Gaussian parameters.</li>
<li>Curated a custom dataset of 1000+ images of bruised strawberries.</li>
<li>Used Grounded SAM2 for strawberry mask annotation.</li>
<li>Trained a YOLOv12 bruise segmentation model to generate pseudo-ground-truth bruise masks.</li>
<li>Supervised MSE loss on the strawberry and bruise parameters, added to the main 3DGS loss.</li>
</ul>"""),
        ("Diffusion policy", """
<p>A diffusion policy with visuo-tactile feedback for careful manipulation.</p>
<ul>
<li>Policy inputs: proprioception, wrist-camera RGB, and tactile feedback.</li>
<li>Tactile signal derived from gel image difference.</li>
<li>The policy learns to swap between tactile and visual feedback depending on phase.</li>
</ul>"""),
        ("Hardware", "<ul><li>DenseTact optical tactile sensors mounted on a parallel-jaw gripper.</li>"
                     "<li>xArm 7 with a wrist camera.</li></ul>"),
        ("My contribution", "<ul><li>Created FruitSplat end to end &mdash; YOLO training, data "
                            "collection, method implementation.</li>"
                            "<li>Collected robot teleoperation demonstrations.</li>"
                            "<li>Trained and evaluated diffusion policies on real-robot "
                            "pick-and-place rollouts.</li></ul>"),
    ],
},
{
    "slug": "tactile-umi",
    "title": "Tactile UMI: In-the-Wild Demonstration Collection with Dense Tactile Fields",
    "short": "A custom UMI-style handheld rig with DenseTact optical tactile sensors, an "
             "iPhone LiDAR/ARKit streaming app, and imitation policies conditioned on dense "
             "tactile fields.",
    "period": "2025 – 2026",
    "org": "Stanford ARMLab",
    "tags": ["Tactile sensing", "Imitation learning", "Data collection", "Hardware design"],
    "featured": True,
    "thumb": "tactile-umi-cad.jpg",
    "thumb_contain": True,
    "thumb_bg": "#2b2b2b",
    "images": [],
    "bento": [
        {
            "type": "video",
            "src": "tactile-umi-data-collection.mp4",
            "span": "span-6",
            "media_class": "ratio-16x9",
            "label": "Data Collection",
            "caption": "Synchronized iPhone RGB/pose stream, ArUco gripper tracking, and live DenseTact optical tactile feeds.",
        },
        {
            "type": "video",
            "src": "tactile-umi-lego-baseline.mp4",
            "span": "span-6",
            "media_class": "ratio-16x9",
            "label": "Real-Robot Rollout",
            "caption": "xArm Lego pick-and-place baseline rollout using the DT-UMI embodiment.",
        },
        {
            "type": "image",
            "src": "tactile-umi-cad.jpg",
            "span": "span-7",
            "media_class": "tall cad-bg",
            "label": "CAD Assembly (V1.5)",
            "caption": "Onshape assembly: geared parallel-jaw linkage, angled DenseTact mounts, ArUco tag plates, and 1&times; iPhone mount.",
        },
        {
            "type": "video",
            "src": "tactile-umi-gripper-actuation.mp4",
            "span": "span-5",
            "media_class": "tall",
            "label": "Hardware Actuation",
            "caption": "Geared parallel-jaw linkage and compliant DenseTact gel domes opening and closing.",
        },
    ],
    "links": {},
    "sections": [
        ("Goal", "<p>Most in-the-wild demonstration data is vision-only. This project asks what "
                 "changes when you can also record what the hand <em>feels</em> &mdash; and whether "
                 "high-resolution dense tactile stress fields (as opposed to net-force sensors) "
                 "make imitation policies more robust on contact-rich manipulation tasks.</p>"),
        ("Hardware design (V1 &rarr; V1.5)", """
<ul>
<li>Adapted the <a href="https://umi-gripper.github.io/">UMI</a>-FT handheld architecture to
integrate <strong>DenseTact</strong> optical tactile sensors and <strong>xArm gripper kinematics</strong>
instead of a parallel-jaw linkage.</li>
<li>Iterated from V1 to V1.5 to solve tipping stability, bearing clamping friction, and
embodiment-transfer reachability &mdash; lowering and angling the DenseTact finger mounts so
grasp geometry transfers cleanly to the real xArm and only the tactile sensors appear in frame.</li>
<li>Designed a custom 1&times; iPhone mount (required for ARKit compatibility) and aligned the
CAD geometry so the xArm wrist camera view matches the handheld DT-UMI viewpoint.</li>
<li>Tracked gripper width via OpenCV using printed <code>4&times;4_50</code> ArUco tags
(~15.7&nbsp;mm with white borders) mounted on the fingers.</li>
</ul>"""),
        ("Software &amp; data collection pipeline", """
<ul>
<li>Built a custom Xcode iPhone app streaming main RGB, LiDAR depth, ARKit pose, and synchronized
timestamps directly to a Linux workstation for both data collection and inference, with locked
constant focal length to prevent autofocus from disrupting ArUco tracking.</li>
<li>Built a live <code>viser</code> visualization tool for real-time demonstration monitoring
and exported a custom DT-UMI URDF from Onshape STL assemblies.</li>
</ul>"""),
        ("Tasks &amp; tactile policy learning", """
<ul>
<li>Targeted tactile-rich manipulation benchmarks: opening push-and-twist medicine bottles,
shape sorting, Lego stacking, whiteboard erasing, and USB insertion.</li>
<li>Trained and evaluated diffusion and consistency policies on multi-GPU SLURM clusters,
exploring tactile conditioning via Hiera calibration-model feature hooks, direct gel RGB /
image-diff inputs, and pretrained tactile encoders (Sparsh, T<sup>3</sup>).</li>
</ul>"""),
    ],
},
{
    "slug": "proception",
    "title": "Imitation Learning for Humanoid Hands",
    "short": "End-to-end imitation learning pipelines for upper-body humanoids and high-DOF "
             "dexterous hands, with tactile sensing for real-world manipulation.",
    "period": "Mar – Jun 2026",
    "org": "Proception AI",
    "tags": ["Humanoids", "Imitation learning", "VR teleoperation"],
    "featured": True,
    "thumb": "proception-icon.svg",
    "thumb_logo": True,
    "images": [],
    "bento": [
        {
            "type": "video",
            "src": "proception-autonomous-egg.mp4",
            "span": "span-6",
            "media_class": "ratio-16x9",
            "label": "Autonomous Rollout",
            "caption": "Autonomous raw egg transfer with five-fingered humanoid hands (real-time, 16&times; repeated transfers, and raw egg verification).",
        },
        {
            "type": "video",
            "src": "proception-bimanual-eggs.mp4",
            "span": "span-6",
            "media_class": "ratio-16x9",
            "label": "Bimanual Transfer",
            "caption": "Bimanual six-egg tray-to-tray transfer using five-fingered dexterous robotic hands.",
        },
    ],
    "links": {"Proception AI": "https://www.proception.ai/"},
    "sections": [
        ("Overview", """
<ul>
<li>Built end-to-end imitation learning pipelines for custom upper-body humanoid robots and
high-DOF dexterous hands, integrating tactile sensing for real-world manipulation.</li>
<li>Collected demonstrations via VR teleoperation to train and evaluate policies on physical
humanoid platforms.</li>
<li>Deployed learned manipulation policies on hardware for fine-grained dexterous manipulation.</li>
</ul>"""),
    ],
},
{
    "slug": "robot-learning-intern",
    "title": "Bimanual Manipulation Data Quality and Policy Evaluation",
    "short": "Designed 50+ long-horizon bimanual tasks, built a Dockerized multi-camera "
             "Kalibr calibration pipeline, trained Pi0 / diffusion / ACT policies across "
             "bimanual, dexterous hand, and humanoid setups.",
    "period": "Summer 2025",
    "org": "WorldEngine AI",
    "tags": ["VLA models", "Diffusion policy", "ACT", "Calibration", "ROS2"],
    "featured": True,
    "thumb": "worldengine-logo.svg",
    "thumb_logo": True,
    "images": [],
    "links": {"WorldEngine AI": "https://www.linkedin.com/company/worldengineai/"},
    "sections": [
        ("Bimanual tabletop data quality &amp; VLA evaluation", """
<ul>
<li>Designed 50+ real-world long-horizon bimanual tabletop tasks spanning diverse objects and
skill modalities.</li>
<li>Implemented training wrappers for diffusion policy and ACT inside the internal policy
framework, and integrated new arm hardware (including URDF joint-direction verification and
joint-mask alignment).</li>
<li>Trained and evaluated Pi0, Pi0-FAST, diffusion policy, and ACT models across on-site and
remote collection-site datasets to quantify how data quality affects policy performance;
diagnosed a Pi0-FAST constant-horizon bug to premature EOS token decoding.</li>
<li>Analyzed operator teleoperation behavior and documented best practices for policy
generalization.</li>
</ul>"""),
        ("Dockerized multi-camera calibration pipeline", """
<ul>
<li>Built a single-container Docker pipeline converting raw 3-camera RealSense D405 MCAP
recordings into ROS bags and running Kalibr (<code>pinhole-radtan</code>, 3&times;3 AprilGrid)
to solve cross-camera extrinsics with sub-pixel reprojection accuracy (0.25&ndash;0.65&nbsp;px).</li>
<li>Added automated validation comparing calibrated extrinsics against a master reference chain
(0.1&deg; rotation and 0.5&nbsp;mm translation thresholds) to gate station readiness across
office locations.</li>
</ul>"""),
        ("Inspire Hand + PiPER arm (DexUMI)", """
<ul>
<li>Collected 13-DOF (7-DOF PiPER arm + 6-DOF Inspire hand) teleoperation datasets with a
GELLO-style leader and dual cameras (top RealSense D405 + wrist OAK camera).</li>
<li>Root-caused jerky initial policy rollouts to an MCAP-to-LeRobot conversion bug producing
step-wise action distributions; iterated data collection (151-episode broad vs. 50-episode
clean-grasp datasets) where ACT achieved the strongest real-robot performance.</li>
<li>Worked within the async client&ndash;server inference stack: 30&nbsp;Hz camera capture,
8&nbsp;Hz WebSocket/msgpack GPU inference into an action-chunk buffer, and 60&nbsp;Hz ZMQ
robot control.</li>
</ul>"""),
        ("Unitree G1 humanoid &amp; LiDAR odometry", """
<ul>
<li>Designed an imitation learning data pipeline combining 29-DOF whole-body teleoperation
(via WBC) with wearable exoskeleton demonstrations (14-DOF upper body + 4-DOF ARKit mapped to
29-DOF) for ACT baseline training.</li>
<li>Deployed Livox MID-360 + FAST-LIO2 on ROS2 and built a ROS2 &rarr; WebSocket bridge
streaming real-time <code>/Odometry</code> pose and velocity for humanoid policy deployment.</li>
</ul>"""),
    ],
},
{
    "slug": "pollination",
    "title": "Robotic Pollination for Indoor Farming via Autonomous Microscopic Inspection",
    "short": "A flower pose estimation pipeline &mdash; YOLO segmentation, RAFT optical flow for "
             "depth, ICP for pose &mdash; for an autonomous indoor strawberry pollinator.",
    "period": "Spring 2024",
    "org": "Georgia Tech Research Institute",
    "tags": ["Perception", "YOLO", "RAFT", "Pose estimation", "ICRA 2025"],
    "featured": False,
    "images": [("pollination-1.jpg", "Robotic pollination system."),
               ("pollination-2.jpg", "Flower pose estimation pipeline.")],
    "links": {"Paper": "https://ieeexplore.ieee.org/document/11127933"},
    "sections": [
        ("Objective", "<p>Create an autonomous robotic pollinator for indoor strawberry flowers, "
                      "with microscopic inspection to verify that pollination actually worked.</p>"),
        ("My contribution", """
<ul>
<li>Trained a custom YOLO detection model for strawberry flowers.</li>
<li>Created the flower pose estimation pipeline:
  <ol>
  <li>Detect the flower and segment it from the scene with the YOLO model.</li>
  <li>Use optical flow (RAFT) to recover depth and reconstruct a 3D point cloud of the flower surface.</li>
  <li>Use ICP to align a template flower pose to the target point cloud, giving pose relative
  to the camera frame.</li>
  </ol>
</li>
</ul>"""),
    ],
},
{
    "slug": "compliant-gripper",
    "title": "Compliant Robotic Gripper with Integrated Ripeness Sensing",
    "short": "A servo-driven four-bar compliant gripper for blackberry harvesting, gated by a "
             "near-IR ripeness sensor and guided by image-based visual servoing.",
    "period": "Fall 2022 – 2023",
    "org": "Georgia Tech Research Institute",
    "tags": ["Mechanical design", "Compliant mechanisms", "Visual servoing", "ICRA 2024"],
    "featured": True,
    "images": [("compliant-gripper-1.jpg", "Fabricated compliant gripper undergoing lab testing.")],
    "links": {"Paper": "https://ieeexplore.ieee.org/document/10610991"},
    "sections": [
        ("Objective", "<p>Develop a compliant soft robotic gripper capable of harvesting "
                      "blackberries without damaging them.</p>"),
        ("Gripper design", """
<ul>
<li>Servo-driven rack-and-pinion actuating a four-bar linkage, with two compliant fingers as
the top links.</li>
<li>Fingers feature 3D-printed TPE bristles that increase contact area and friction while
limiting pressure points.</li>
<li>Small form factor for navigating occlusions and closely packed berries (cluster picking).</li>
</ul>"""),
        ("Perception", """
<ul>
<li>Near-IR ripeness sensor gates harvest attempts by ripeness before the gripper actuates.</li>
<li>Endoscopic camera for close-range imaging inside dense canopies.</li>
<li>YOLO object detector on endoscopic frames to localize target berries.</li>
</ul>"""),
        ("Control and planning", """
<ul>
<li><strong>Image-based visual servoing:</strong> an image Jacobian iteratively centers and
approaches the target with fine accuracy.</li>
<li><strong>Stereo approach:</strong> two images with a known baseline triangulate 3D position
for a faster, coarser approach.</li>
<li>System I/O: Arduino Uno drives the servo over serial to a host laptop; UR5 arm controlled
via Python over Ethernet to the UR control box.</li>
</ul>"""),
        ("Bench testing", """
<ul>
<li>Custom 3D-printed artificial stems glued to store-bought blackberries, on mountable
&ldquo;tree&rdquo; fixtures for repeatable tests.</li>
<li>Varied stem geometry to produce a range of retention forces, characterizing grip and tear
thresholds across conditions.</li>
<li>Iterated on linkage geometry, bristle density, and grasping method.</li>
</ul>"""),
        ("My contribution", "<p>I created the mechanical design of the gripper, the NIR sensor, and "
                            "the testing setup. Lab mates carried out field testing over the summer "
                            "to complete the work for publication.</p>"),
    ],
},
{
    "slug": "tendon-gripper",
    "title": "Tendon-Driven Soft Robotic Gripper for Automated Blackberry Harvesting",
    "short": "Urethane-rubber fingers actuated by tendons, with integrated ripeness sensing. "
             "88% detachment success rate in Georgia field tests.",
    "period": "Summer 2022",
    "org": "Georgia Tech Research Institute",
    "tags": ["Soft robotics", "Injection molding", "CAD", "ICRA 2023"],
    "featured": True,
    "thumb_contain": True,
    "thumb_bg": "#ffffff",
    "images": [("tendon-gripper-1.jpg", "CAD design of the gripper."),
               ("tendon-gripper-2.jpg", "Fabricated gripper with a real blackberry.")],
    "links": {"Paper": "https://ieeexplore.ieee.org/document/10160893"},
    "sections": [
        ("Motivation", "<p>Growing demand for food, coupled with continuing labor shortages, "
                       "motivates automated agricultural harvesting. Some specialty crops can be "
                       "harvested with existing modalities, but blackberries and raspberries "
                       "require delicate handling &mdash; damage directly hits marketability. That "
                       "makes them a natural fit for soft robotics.</p>"),
        ("Technical details", "<p>Urethane-rubber fingers created by injection molding, with 3D-printed "
                              "molds and finger bones. Tendons are fishing line actuated by a micro "
                              "servo and spool &mdash; increasing spool size let a weak servo pull the "
                              "tendons effectively. An endoscopic camera drives image-based visual "
                              "servoing and live blackberry detection. The ripeness sensor pairs LEDs "
                              "with a photodiode.</p>"),
        ("Results", "<p>Field tested with blackberries in Georgia at an <strong>88% detachment success "
                    "rate</strong>. Mounted on a UR5, the gripper harvested 3 artificial blackberries "
                    "via image-based visual servoing in under five minutes.</p>"),
        ("My contribution", "<p>A 6-person project. I was responsible for integrating the camera, "
                            "sensor, custom spool, and servo system into the gripper, and improved the "
                            "finger and base design from the previous student&rsquo;s version. I did "
                            "100% of the CAD modeling and assembly for the final design iteration.</p>"),
    ],
},
{
    "slug": "battery-sorting",
    "title": "Automated Battery Sorting and Disposal Machine",
    "short": "Undergraduate capstone: a consumer-facing machine that sorts alkaline from "
             "lithium-ion batteries and wax-dips the lithium cells to prevent recycling fires.",
    "period": "Spring 2024",
    "org": "Georgia Tech &middot; Capstone",
    "tags": ["Mechanical design", "Raspberry Pi", "Classification", "2nd place"],
    "featured": False,
    "images": [("battery-sorting-3.jpg", "The assembled sorting machine."),
               ("battery-sorting-1.jpg", "CAD of the sorting mechanism."),
               ("battery-sorting-2.jpg", "Internal servo-driven rack pusher.")],
    "links": {},
    "sections": [
        ("Motivation", "<p>Improper disposal of consumer batteries causes fires at recycling centers. "
                       "The goal was to sort alkaline from lithium-ion batteries automatically, and "
                       "make the lithium cells safe to transport.</p>"),
        ("Mechanical", "<p>Cylindrical batteries are mechanically separated from coin cells. Alkaline "
                       "and lithium-ion cylindrical cells go to different chambers via a servo-driven "
                       "gear-rack pusher. Lithium-ion cells are dipped in a wax tank by a servo-driven "
                       "dipping system before dropping into waxed storage. Three servos total, mostly "
                       "3D-printed PLA parts with acrylic plating for structure.</p>"),
        ("Control", "<p>A Raspberry Pi drives all three servos. A Pi camera feeds a classification "
                    "model that identifies each cylindrical battery as alkaline or lithium-ion. A "
                    "touchscreen panel handles consumer interaction and shows what has been recycled.</p>"),
        ("Results", "<p>2nd place in the Create-X capstone class; honorable mention at the 2024 "
                    "Georgia Tech Capstone Expo.</p>"),
        ("My contribution", "<p>Team of 7. I contributed significantly to the mechanical design and "
                            "fabrication of the system.</p>"),
    ],
},
{
    "slug": "nir-sensor",
    "title": "Near-Infrared Reflectance Blackberry Ripeness Sensor",
    "short": "A non-destructive ripeness sensor built around 870&nbsp;nm reflectance, because "
             "near-ripe and ripe blackberries look identical to a camera.",
    "period": "Spring 2022",
    "org": "Georgia Tech Research Institute",
    "tags": ["Sensor design", "Optics", "Arduino", "Solo project"],
    "featured": False,
    "images": [("nir-sensor-1.jpg", "CAD design of the ripeness sensor."),
               ("nir-sensor-2.jpg", "Fabricated ripeness sensor.")],
    "links": {},
    "sections": [
        ("Objective", "<p>Develop non-destructive ripeness sensing for blackberries, to be built "
                      "into an autonomous harvesting system. This matters because traditional "
                      "computer vision on color alone is not enough &mdash; near-ripe blackberries "
                      "look almost identical to fully ripe ones.</p>"),
        ("Technical details", "<p>The sensor exploits near-infrared reflectance: at certain "
                              "wavelengths, blackberries reflect differently depending on ripeness. "
                              "I characterized wavelengths and incident angles, settling on "
                              "<strong>870&nbsp;nm</strong> at a <strong>35&deg;</strong> incident "
                              "angle. Seven 870&nbsp;nm LEDs illuminate the fruit and a single "
                              "850&nbsp;nm photodiode reads reflectance. Housing designed in "
                              "SolidWorks and 3D printed in PLA; Arduino control with a voltage "
                              "divider for signal amplification.</p>"),
        ("Results", "<p>The sensor reliably separates fully ripe from unripe fruit &mdash; average "
                    "reflectance of 16.78 versus 21.70 in field testing. Next steps would be "
                    "stronger illumination and higher sensitivity to resolve near-ripe from "
                    "fully ripe.</p>"),
        ("My contribution", "<p>Sole contributor.</p>"),
    ],
},
{
    "slug": "me2110",
    "title": "Competition Robot (ME 2110)",
    "short": "A pneumatic-launch, solenoid-release competition machine that scored maximum "
             "points on the field with no outside interference.",
    "period": "Spring 2022",
    "org": "Georgia Tech",
    "tags": ["Mechanical design", "Pneumatics", "CAD"],
    "featured": False,
    "images": [("me2110-1.jpg", "CAD design of the robot."),
               ("me2110-2.jpg", "The fabricated robot.")],
    "links": {},
    "sections": [
        ("Objective", "<p>Build a machine that scores as many points as possible across three "
                      "tasks: launching a 3D-printed figurine into a 2-foot rotating hollow dome, "
                      "knocking over upright sponges, and moving rubber dog bones between areas.</p>"),
        ("Technical details", "<p>The launcher is two laser-cut MDF pieces forming an arm with a "
                              "3D-printed figurine holder at the end; a pneumatic piston drives the "
                              "arm up and uses rotational momentum to fling the figurine into the "
                              "dome. Sponges are knocked over by releasing PVC pipes held by "
                              "solenoid-controlled mechanisms &mdash; actuating the solenoid pulls a "
                              "lock out of the constraining gates and lets gravity drop the pipes. "
                              "Dog bones are moved by a dual linear gear-rack system that squeezes "
                              "them, plus a single-motor rear-wheel drivetrain.</p>"),
        ("Results", "<p>Scored maximum points on the field with no outside interference, completing "
                    "every required task.</p>"),
        ("My contribution", "<p>4-person team. I was the main contributor to design, CAD modeling, "
                            "and fabrication.</p>"),
    ],
},
{
    "slug": "peach-pruning",
    "title": "Peach Tree Pruning Self-Alignment Mechanism",
    "short": "A 2-DOF end effector that aligns itself to a target branch using feedback from "
             "seven touch sensors, for an automated pruning system.",
    "period": "Fall 2021",
    "org": "Georgia Tech",
    "tags": ["Mechanical design", "Sensing", "Arduino"],
    "featured": False,
    "images": [("peach-pruning-1.jpg", "CAD design of the mechanism."),
               ("peach-pruning-2.jpg", "Fabricated prototype.")],
    "links": {},
    "sections": [
        ("Objective", "<p>Peach tree pruning is labor intensive and time consuming. The goal was a "
                      "self-aligning mechanism for an automated pruning system &mdash; responsible "
                      "for aligning itself to a target branch once the arm gets it close.</p>"),
        ("Technical details", "<p>A two-degree-of-freedom system using two digital servos, relying "
                              "on a robot arm for the remaining degrees of freedom. Alignment uses "
                              "feedback from 7 touch sensors and their pads. All components CAD "
                              "designed in SolidWorks and 3D printed, controlled by Arduino.</p>"),
        ("Results", "<p>Mounted on a UR5 and tested against a 3D-printed model peach branch. It "
                    "aligned successfully from 4 different approach angles.</p>"),
        ("My contribution", "<p>Team project for a research-based course, 6 people on the mechanical "
                            "sub-team. I came up with the design concept and did a majority of the "
                            "CAD and fabrication.</p>"),
    ],
},
]
