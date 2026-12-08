"""Privacy Policy and Terms of Service for Pixel Glitch, as page sections.

Written against what the game actually does (see the game repository's
SteamSystem, SaveSystem, AnalyticsSystem and SettingsPanelSystem docs): a paid
single-player game with no own servers, no account and no in-app purchases.
Steam handles sign-in, achievements, leaderboards and cloud saves; analytics
only ever runs after the player says yes. Change a section here when the game
starts collecting something new, bump UPDATED, and rebuild.
"""

UPDATED = "December 2026"

PRIVACY_INTRO = (
    "This Privacy Policy explains what data {game} handles, why, who processes it, and the choices you have. "
    "{game} is a single-player game: we run no game servers, you never create an account with us, and the game "
    "sells nothing inside itself. If you play in the European Economic Area or the United Kingdom, this policy "
    "also describes your rights under the GDPR."
)

PRIVACY = [
    ("Who We Are", """
<p>{game} is developed and published by Tiny Depth Studio (&ldquo;we&rdquo;, &ldquo;us&rdquo;). For the data
described here we act as the data controller. You can reach us at the address in section 11.</p>
"""),
    ("Data the Game Handles", """
<p>We never ask for your name, email address, postal address or payment details. The game handles only the
following:</p>
<ul>
<li><strong>Game progress and settings.</strong> Layers and sectors reached, upgrades, passives, Source,
Fragments, the skill tree, statistics, codex discoveries and your settings. They are saved on your device and, if Steam Cloud is enabled
for your account, synchronised through your Steam Cloud storage. We do not receive them.</li>
<li><strong>Steam features.</strong> The game uses Steamworks for achievements, leaderboards, screenshots and
cloud saves. Steam knows which Steam account is playing; the game itself sends your Steam ID only with feedback you
choose to send (below).</li>
<li><strong>Leaderboards.</strong> When you reach a leaderboard result (full clear time, guardians defeated,
agents destroyed), the score is uploaded to Steam and shown to other players together with your Steam profile
name and avatar, as Steam leaderboards always are.</li>
<li><strong>Photos.</strong> Photo mode and the clean screenshot key save PNG images to the Pixel Glitch
folder in your Pictures folder and add them to your Steam screenshot library. They stay on your device and in
Steam unless you share them yourself.</li>
<li><strong>Feedback you choose to send.</strong> When you press Send on the in-game feedback page, your
message, the game version, your Steam ID and one line about where you are in the game (current layer and
sector, highest layer, play time, reboots, upgrades bought and game language) are submitted to a Google Form
and stored in Google&rsquo;s systems. Nothing is sent until you press Send, and feedback is not public.</li>
<li><strong>Play statistics, only if you agree.</strong> See section 04.</li>
</ul>
"""),
    ("Why We Use It, and Our Legal Basis", """
<ul>
<li><strong>To run the game</strong> &mdash; keeping your save, unlocking achievements and showing
leaderboards. Legal basis: performance of our agreement with you.</li>
<li><strong>To answer your feedback</strong> &mdash; reading and following up on what you send us from the
feedback page. Legal basis: our
legitimate interest in improving the game, and your choice to send it.</li>
<li><strong>To improve the game</strong> &mdash; balancing difficulty, seeing where players get stuck and
fixing errors, using play statistics. Legal basis: your consent.</li>
</ul>
"""),
    ("Play Statistics and Your Consent", """
<p>A few minutes into your first session the game asks whether you want to share anonymous play statistics.
Nothing is sent until you answer yes: if you decline, no analytics service starts, the statistics held in
memory while the question was open are discarded and nothing leaves your device.</p>
<p>If you agree, the game sends statistics to <strong>GameAnalytics</strong> (Denmark):
progress milestones (layers and sectors cleared, layers failed, guardians, reboots, achievements), upgrades
bought, passive and skill tree choices, tutorial, guide and photo mode use, offline earnings, session length,
language and settings changes, the game version, your device type and operating system, and error reports. The statistics are not
linked to your Steam account. GameAnalytics processes the IP address your device uses to reach it in order to
deliver the data.</p>
<p>You can change your mind at any time with Settings &rarr; Share play statistics. Turning it off stops
anything further from being sent; it does not affect the rest of the game. We do not use this data for
advertising and we do not sell it.</p>
"""),
    ("Service Providers", """
<ul>
<li><strong>Valve / Steam</strong> &mdash; distribution, payment, sign-in, achievements, leaderboards, cloud
saves and screenshots, under Valve&rsquo;s own privacy policy.</li>
<li><strong>Google</strong> &mdash; Google Forms receives the feedback you choose to send from the game.</li>
<li><strong>GameAnalytics</strong> &mdash; play statistics and error reports, only if you have agreed.</li>
</ul>
<p>We do not share your data with anyone else, and we do not sell it.</p>
"""),
    ("International Transfers", """
<p>Our providers may process data outside your country, including outside the European Economic Area. Where
that happens, transfers rely on the safeguards those providers put in place, such as the European
Commission&rsquo;s standard contractual clauses.</p>
"""),
    ("How Long Data Is Kept", """
<ul>
<li><strong>Save data</strong> &mdash; stays on your device and in Steam Cloud until you delete it, for example
with Settings &rarr; Reset or by removing the game&rsquo;s save folder.</li>
<li><strong>Leaderboard scores</strong> &mdash; kept by Steam for as long as the leaderboard exists. We remove a
score on request.</li>
<li><strong>Play statistics</strong> &mdash; retained by GameAnalytics under its own retention schedule.</li>
<li><strong>Feedback</strong> &mdash; kept in Google Forms for as long as we need it to follow up, and deleted
on request.</li>
</ul>
"""),
    ("Your Rights", """
<p>Depending on where you live, you may have the right to access the data we hold about you, to have it
corrected or deleted, to restrict or object to its use, to receive a copy in a portable format, and to
withdraw consent you have given.</p>
<p>To exercise any of these, email us at the address in section 11. Because the statistics are anonymous, we
may be unable to find data that belongs to you; we will tell you if that is the case. We will reply within 30
days. If you are in the EEA or the UK and are unhappy with our reply, you may complain to your local data
protection authority.</p>
"""),
    ("Children&rsquo;s Privacy", """
<p>The game is not directed at children under 13, or under the minimum age of digital consent in your country
(up to 16 in parts of the European Economic Area). We do not knowingly collect data from children below that
age. If you believe a child has sent us data, contact us and we will delete it.</p>
"""),
    ("Changes to This Policy", """
<p>We may update this policy. Changes are posted on this page with a revised date. If a change materially
affects how data is used, we will tell you in the game before it takes effect.</p>
"""),
    ("Contact Us", """
<p>Questions about this policy, or a request about your data:</p>
<div class="contact"><a href="mailto:{email}">{email}</a></div>
"""),
]

TERMS_INTRO = (
    "These Terms of Service govern your use of {game} (the &ldquo;Game&rdquo;), published by Tiny Depth Studio. "
    "By installing or playing the Game you agree to them. The Game is sold and distributed through Steam, so "
    "Valve&rsquo;s Steam Subscriber Agreement applies to you as well; for the purchase itself, Steam&rsquo;s "
    "terms govern."
)

TERMS = [
    ("Who May Play", """
<p>You need a Steam account in good standing to play. The Game is not directed at children under 13, or under
the minimum age of digital consent in your country. If you are a minor where you live, you may only play with
the consent of a parent or guardian, who accepts these Terms on your behalf.</p>
"""),
    ("Your Licence", """
<p>When you buy the Game on Steam, we grant you a personal, non-exclusive, non-transferable licence to install
and play it for your own entertainment. The Game is licensed to you, not sold.</p>
<p>You may record, stream and publish videos and screenshots of your own gameplay, including on monetised
channels. That permission does not extend to redistributing the Game itself, its assets or its code.</p>
"""),
    ("What You May Not Do", """
<ul>
<li>Reverse-engineer, decompile or modify the Game, except where the law expressly allows it.</li>
<li>Edit save files, memory or the Game&rsquo;s files to post leaderboard scores or unlock achievements you did
not earn.</li>
<li>Use external cheats, bots or automation tools to post leaderboard scores.</li>
<li>Copy, sell or redistribute the Game or any part of it.</li>
</ul>
<p>What you do in your own single-player save is your business; the rules above protect the leaderboards and
achievements other players compete on. Everything built into the Game itself, such as permanent packets, the
Backdoor and Daemon Turrets, passives and the skill tree, is part of the Game and always allowed.</p>
"""),
    ("Purchase and Refunds", """
<p>The Game is a one-time purchase on Steam and contains no in-app purchases, loot boxes or virtual currency
for sale. Payment is handled entirely by Valve; we never receive your payment details.</p>
<p>Refunds go through Steam under Valve&rsquo;s refund policy. If you live in the European Economic Area or the
United Kingdom, your statutory rights for faulty or misdescribed digital content are not affected.</p>
"""),
    ("Updates and Changes", """
<p>We may update the Game to fix problems, rebalance it or add content. An update may change how upgrades,
agents or layers behave. Steam installs updates automatically.</p>
"""),
    ("Save Data", """
<p>Your progress is saved on your device and, where enabled, in Steam Cloud. We take care to keep save files
compatible across updates, but we cannot guarantee that a save survives hardware failure, reinstalls or cloud
sync conflicts. Resetting your progress in the Game is permanent.</p>
"""),
    ("Leaderboards and Achievements", """
<p>Leaderboards and achievements run on Steam. We may remove scores that were clearly not earned in the Game,
or that break section 03. If you think a score was removed by mistake, email us at the address in section 12
and we will review it.</p>
"""),
    ("Ownership", """
<p>The Game and everything in it &mdash; code, art, audio, text and trademarks &mdash; is owned by us or
licensed to us, and is protected by copyright and other laws. Nothing in these Terms transfers those rights to
you.</p>
"""),
    ("Disclaimer and Liability", """
<p>To the extent permitted by law, the Game is provided &ldquo;as is&rdquo;, and we do not warrant that it will
be free of faults or interruptions.</p>
<p>We are liable for damage caused by our own intent or gross negligence, for death or personal injury caused
by our negligence, and for anything else that cannot be excluded by law. Otherwise, our total liability to you
is limited to the amount you paid for the Game.</p>
<p>If you are a consumer, you keep all the rights your local law gives you, and nothing in these Terms limits
them.</p>
"""),
    ("Changes to These Terms", """
<p>We may update these Terms. Changes are posted on this page with a revised date. If a change materially
affects your rights, we will tell you in the Game before it takes effect.</p>
"""),
    ("Governing Law", """
<p>These Terms are governed by the laws of the Republic of T&uuml;rkiye, and the courts of T&uuml;rkiye have
jurisdiction. If you are a consumer living elsewhere, this does not take away the protection of the mandatory
laws of your country, and you may bring proceedings there.</p>
"""),
    ("Contact Us", """
<p>Questions about these Terms or a removed score:</p>
<div class="contact"><a href="mailto:{email}">{email}</a></div>
"""),
]
