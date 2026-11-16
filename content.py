# ---------------------------------------------------------------
# All site content lives here. Edit this file, then run:
#     python3 build.py
# ---------------------------------------------------------------

SITE = {
    "name": "Alex Qiu",
    "tagline": "Robotics researcher working on dexterous manipulation, "
               "tactile sensing, and robot learning.",
    "bio": """
I build robots that handle delicate things. My research spans visuo-tactile
imitation learning, 3D Gaussian Splatting for inspection, and the mechanical
design of soft grippers for agricultural harvesting.

I recently finished my M.S. in Mechanical Engineering at Stanford, where I
worked in the <a href="https://arm.stanford.edu/">ARMLab</a> with Prof. Monroe
Kennedy III. Before that I was at Georgia Tech, designing fruit-harvesting
grippers at GTRI.
""",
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
    {"role": "Robot Software Intern", "org": "Proception AI",
     "period": "Mar – Jun 2026", "where": "Palo Alto, CA"},
    {"role": "Robotics MS Researcher", "org": "Stanford ARMLab",
     "period": "Sep 2024 – Jun 2026", "where": "Stanford, CA"},
    {"role": "Robot Learning Intern", "org": "Stealth robotics AI startup",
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
    "slug": "dexfruit",
    "title": "DexFruit: Dexterous Manipulation and Gaussian Splatting Inspection of Fruit",
    "short": "A visuo-tactile diffusion policy for handling soft fruit, paired with "
             "FruitSplat &mdash; a 3D Gaussian Splatting method that quantifies bruising.",
    "period": "Fall 2024 – Summer 2025",
    "org": "Stanford ARMLab",
    "tags": ["Imitation learning", "Tactile sensing", "3D Gaussian Splatting", "RA-L 2025"],
    "featured": True,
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
    "short": "A custom UMI-style handheld rig with DenseTact optical tactile sensors, and "
             "imitation policies conditioned on calibrated per-pixel force fields.",
    "period": "2025 – 2026",
    "org": "Stanford ARMLab",
    "tags": ["Tactile sensing", "Imitation learning", "Data collection"],
    "featured": True,
    "images": [],
    "links": {},
    "sections": [
        ("Goal", "<p>Most in-the-wild demonstration data is vision-only. This project asks what "
                 "changes when you can also record what the hand <em>feels</em> &mdash; and whether "
                 "dense tactile fields make imitation policies more robust on contact-rich tasks.</p>"),
        ("What I built", """
<ul>
<li>A custom <a href="https://umi-gripper.github.io/">UMI</a>-based data collection system
integrating DenseTact optical tactile sensors, for collecting demonstrations outside the lab.</li>
<li>Trained and evaluated imitation learning policies conditioned on calibrated dense tactile
fields &mdash; raw gel images plus per-pixel displacement, normal force, and shear stress.</li>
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
    "images": [],
    "links": {},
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
    "short": "Designed 50+ long-horizon bimanual tasks, trained Pi0 / diffusion policy / ACT "
             "models on them, and built the calibration tooling that kept setups aligned "
             "across offices.",
    "period": "Summer 2025",
    "org": "Stealth robotics AI startup",
    "tags": ["VLA models", "Diffusion policy", "ACT", "Calibration", "ROS2"],
    "featured": True,
    "images": [],
    "links": {},
    "sections": [
        ("Bimanual tabletop data quality", """
<ul>
<li>Designed 50+ real-world long-horizon bimanual tabletop tasks spanning a range of objects
and skill modalities.</li>
<li>Implemented a wrapper for training diffusion policy and ACT inside the company's training framework.</li>
<li>Integrated new robot arm setups into the policy training framework.</li>
<li>Trained and evaluated Pi0 generalist, diffusion policy, and ACT models on long-horizon
tabletop tasks &mdash; using both on-site data and data from a similar setup in Vietnam, to
verify data quality across collection sites.</li>
<li>Analyzed operator teleoperation behavior and wrote up best practices for policy
performance and generalization.</li>
</ul>"""),
        ("Inspire Hand + PiPER arm (DexUMI)", """
<ul>
<li>Collected teleoperation data with DexUMI hardware using a GELLO-style design for an
Inspire hand on a PiPER arm &mdash; 13 DOF, tabletop tasks.</li>
<li>Trained diffusion and ACT policies on that data and validated them on the real robot.</li>
</ul>"""),
        ("Bimanual calibration pipeline", """
<ul>
<li>Built an automated calibration pipeline for bimanual tabletop alignment across office locations.</li>
<li>Integrated a ROS-driven Kalibr AprilTag tool with custom Python visualization for
multi-camera bimanual calibration.</li>
<li>Packaged it in a Docker container so it runs anywhere.</li>
</ul>"""),
        ("Unitree G1 LiDAR setup", "<ul><li>Built a ROS2 &rarr; WebSocket bridge streaming Unitree G1 "
                                   "humanoid position and velocity via FAST-LIO2 for policy deployment.</li></ul>"),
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
