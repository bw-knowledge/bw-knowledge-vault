---
title: "Wiretapping the SERPs and betting on the future of search Mark Williams"
created: 2026-12-04
source: "Telegram file: Wiretapping_the_SERPs_and_betting_on_the_future_of_search_Mark_Williams.md"
tags:
ContentType: "Article"
captured_via: "Telegram (file)"
captured_at: "2026-12-04T17:43:31.173Z"
---

In summary, language distribution and factors beyond direct control are increasingly determining search success, shifting SEO strategy from tactical lever-pulling toward influence-building through digital PR, content freshness alignment, and brand authority.

## Suggested Topics

AI search optimization, LLM grounding mechanisms, Search ranking factors

## Matched Topics

[[Generative Engine Optimisation (GEO)]], [[Large Language Models (LLMs)]], [[Retrieval Augmented Generation (RAG)]], [[Google AI Overviews]], [[AI Citations]], [[Grounding]], [[Chunking]], [[Freshness]], [[User Intent]], [[Digital PR]], [[EEAT]], [[Indexing]], [[Ranking Factors]]

## Headlines

- **AI has shifted uncontrollable ranking levers far beyond the direct reach of SEO practitioners.** Language distribution—the collective text across the internet—now represents a massive lever that individual sites cannot control, only influence through strategies like digital PR and community building.

- **ChatGPT uses query-specific freshness windows to filter content sources during grounding.** Network analysis reveals ChatGPT sends time-frame variables ranging from 2 days for stock prices to 10 years for evergreen topics, meaning content outside these windows will not be cited even if retrieved.

- **Google's AI Overviews selection process uses a threshold system rather than ranking candidates.** The patent reveals Google breaks summaries into pieces, finds candidate pages that meet a yes-or-no quality threshold, and assigns citations to the first match—not necessarily the best match.

- **ChatGPT's brand shortlisting in search queries represents an anti-spam countermeasure, not organic relevance.** The model pre-loads specific trusted brands based on parametric memory rather than live web grounding, limiting discovery of smaller publishers.

- **Optimization now depends on stacking marginal gains across freshness windows, language distribution, and citation thresholds.** Individual edges—updating content within query freshness windows, earning brand mentions, building links—compound because they cannot be easily copied and feed into invisible recommendation networks like WhatsApp and Slack.

## Things

- **People:** Mark Williams-Cook, Jack Chambers-Ward, Siganthan Mahanathasan, Rishi Bhargava, Tom Capper, Sundar Pichai, Martin Splitt, Kyle Roster McGregor, Charlie Warzel, Peter Soros, Steven van Wessum, Jean-Luc Gavelle, Mordy Oberstein
- **Places:** MozCon, brightonSEO, Zed Moscom, Optimizy Cambridge, SEO FOMO London, Hive MCR, Antalya
- **Numbers:** 13 November (MozCon date); 2 days (ChatGPT freshness window for stock prices); 1 year (ChatGPT freshness window for AI chat software reviews); 10 years (ChatGPT maximum freshness window); May (Hive MCR conference month)
- **Things:** Chrome extension, Fan Out Fox, Labrador (retrieval mechanism), ChatGPT, Google Gemini, Perplexity, Claude, Google AI Mode, Google AI Overviews, AltaVista, Reddit, WhatsApp, Slack, GA4, Navboost system, GLUE system, US Patent 11769017B1
- **Concepts:** Language distribution, GEO (Generative Engine Optimisation), grounding, freshness windows, parametric memory, agentic web, capitalism friction, query-dependent factors, query-independent factors, digital PR, citation selection, threshold matching, cite first-match, Vibe Coding, dead internet theory, bot-driven influence, E-E-A-T, Navboost, invisible web recommendations

---

## Full Article

![](https://www.youtube.com/watch?v=xOuP70njoP8)

Jack Chambers-Ward and Mark Williams-Cook catch up on what Mark has been researching and speaking about, including Mark’s MozCon 2026 talk on making bets on the future of search and how AI increases ranking factors outside of our direct control.  
  
Follow Mark:  
\- LinkedIn: https://www.linkedin.com/in/markseo/  
\- YouTube: @mwcsearch  
\- Core Updates: https://coreupdates.com/  
\- Substack: https://markwilliamscook.substack.com/  
  
The Candour dynamic duo discuss ChatGPT’s brand shortlisting as an anti-spam move, the risks of bot-driven influence, and why strategies should focus on influence rather than simple lever pulling.  
  
Mark shares findings from his brightonSEO talk on reverse-engineering browser network data, including evidence that ChatGPT sends query-specific freshness windows and when it relies on parametric memory instead of web grounding.  
  
Chapters  
00:00 Introduction  
00:55 Mark’s MozCon talk preview  
01:46 What levers can we control in AI SEO?  
06:00 Spam brand and building trust  
09:45 The agentic web  
12:01 Capitalism friction w  
14:50 Mark’s brightonSEO talk  
18:20 The ChatGPT freshness window  
23:02 Differences between LLMs  
26:52 The SEO Patent Podcast  
27:33 AI content fatigue  
28:12 Google’s patent on AI summaries  
29:33 How Google picks sources in AI Overviews  
31:47 Build trust with links and freshness  
33:11 How citation selection works  
36:35 Optimising for citations  
39:36 Clicks, claims and metrics  
41:19 Navboost and SERP data  
43:25 Wrap up and upcoming events

## Transcript

### Introduction

**0:00** · Hello and welcome to this week's episode of Search with Candor. I'm back in the Candor Studio. I'm Jack \[clears throat\] Chambers-Ward, and I'm joined by Mark Williams-Cook.

**0:07** · Hello.

**0:07** · Welcome back, Mark. Been a while.

**0:09** · We always say this.

**0:10** · I know. I know. You've been traveling a lot. You've been speaking, preparing lots of talks, and we're going to cover some of your recent talks and upcoming talk and a couple of other interesting things on this week's episode.

**0:21** · I feel like we just need a little bit of a catch up, talk about cool things you've been discovering and talking about, things the industry has been talking about as well, right?

**0:28** · Yeah. There's quite a lot of stuff on my radar at the moment that's made me go, uh.

**0:34** · I feel like that's happening a lot where we've had this kind of internal discussion a lot of what's been going on cuz I feel like obviously there's a lot of noise in the industry at the moment. And I feel like actually finding things that work, things that give results and actual data behind a lot of the stuff people are talking about all the time when it comes to AI search and LLMs and all that kind of stuff.

### Mark’s MozCon talk preview

**0:55** · So let's kick off with your upcoming MozCon talk topic, shall we?

**0:59** · Yes. So us more about that.

**1:01** · Yeah, I'm really excited about this. So MozCon is the 13th of November. Uh it's my first time speaking at MozCon. And they specifically asked me to do a talk about the kind of making bets on the future of search.

**1:19** · Mm.

**1:19** · So crystal ball gazing stuff.

**1:22** · Um but it actually lines up really closely with a lot of the work and research I've been doing uh this year around that. And when you put together talks like this and I 'm doing bits of research, it's really cool sometimes you have these moments where bits of the puzzle kind of come together and you're like, oh yeah, this is like a this is an interesting direction.

### What levers can we control in AI SEO?

**1:46** · \[clears throat\] And for me the the one of the things I'm going to cover and it it relates to this whole debate about is SEO dead?

**1:55** · Is it GEO now?

**1:57** · is around how AI has increased the amount of levers that are out of our reach to pull when it comes to search. So let me walk you back through that little bit. I was thinking about back in the day when you had like AltaVista, say, right? And search engines like this.

**2:19** · You've got an AltaVista t-shirt and I you know all about that. Yeah.

**2:21** · Love AltaVista.

**2:23** · But those search engines basically worked on the premise that it was pretty much what was on your page that was what controlled how you ranked. So you had one massive great lever that was directly under your control and that was problematic because everyone just spanned the heck out of it basically.

**2:39** · And then that's when Google came along and they were like we're going to give other websites a load of levers and it's unspammable because you know they're going to decide to link to you.

**2:49** · other people to link to you. That's crazy.

**2:51** · And then people are like oh wait we can just pay people to pull the levers and we can make our own levers and yada yada and this kind of progressed down you know where user signals like various [[machine learning]] models. So we got more and more of these levers that were kind of out of reach.

**3:07** · And that's I think gone up exponentially now when I think about I would call it like language distribution and by language distribution I mean all of the text on the internet is now every little word is a tiny tiny little lever that's out of your control cuz it's written by someone else and it would be impossible for you to write a statistically significant chunk of the entire internet yourself, right?

**3:31** · And I found this a really interesting concept because directly relates to what we saw in ChatGPT 5.6 which was a model update where we saw a astronomical spike in how in rather in the site search queries for specific brands um that ChatGPT was doing internally. So this meant if you were searching for uh like best video editing software ChatGPT was already from its model, saying here's five or six brands that I trust for that.

**4:07** · And kind of pre-loading them.

**4:08** · And pre-loading them, right?

**4:10** · And that's coming from this language distribution from this model, which is just unfathomably out of your control to You can only influence it. You can't control it. And that framed to me the I think this debate between people that say SEO is dead are people that have done are still trying to do SEO tactics at a very lever pulley, i.e., we're going to update keywords on our page, we're going to buy some links.

**4:37** · Whereas the other people doing SEO, which is more like how do we influence these people? For instance, how do we do digital PR? How do we get people to be interested in this?

**4:49** · Those the ripples of that kind of tactic are felt within language distribution, etc., as you get coverage picked up, you build communities. So that was just a really interesting thing for me again about the direction of search and something I'm going to going to cover in MozCon.

**5:05** · Nice. Yeah, I think that's a Like you said, we get kind of the industry kind of gets ahead of itself a lot and we think that use the influence and actually control there. And I think a lot of us And again, always as I do on this show, hold my hands up and say I've been guilty of this in the past, like thinking you control something when you actually can only influence it. You think you have more power over something than you do. And exactly so they're like as much as all of these systems are evolving and things like that, that changes over time as well.

**5:36** · Where does that kind of fit into I guess like where you think the future of search is going? Do you think there's more of this kind of pre-loading kind of stuff going to be happening in terms of LLMs and and that kind of Yeah.

**5:50** · them having more of a uh easy access reference in the way I don't know. We'll get on to more of like ChatGPT indexing and stuff like that in a bit as well.

**5:59** · Yeah, search is a really that's a really interesting question, right? Because I again, I was thinking this. And at the moment it feels like, so take ChatGPT as an example because we can see, as I said, it's doing this short list from the model.

### Spam brand and building trust

**6:15** · I feel that was introduced as a bit of a knee-jerk reaction to reduce spam because the big not problem but kind of scab if you like on the side of LLMs was people having really wild success with stuff like listicles and self-promotional articles.

**6:34** · Because of the nature of how AI kind of overviews um and summarization works those that structure format naturally clicked quite well and it resulted in more listicles probably than should have happened being surfaced from what you would deem as like low quality websites or not really relevant websites. So it feels like just sticking to bigger brands, i.e.

**7:07** · ones that have their own bump in the language graph because they're so big, feels like a safe, easy way for people like ChatGPT to deal with that.

**7:17** · Although itself is quite limiting I think we'll see a closer approach to what Google's worked on for so many years, which again still isn't perfect, but they have such a huge amount of work that goes into relevance and authorship and can this source be trusted? Because that's the thing that gets missed at least at the basic level from large language models, which is all sources are kind of treated as as equal.

**7:44** · It's just what gets said the most, which again \[clears throat\] leads you down a rather dark road of dead internet theory and is the optimal thing to do to get loads of bots just having conversations with each other about how great your brand is as convincingly as possible and we've got obviously bots that are passing the old Turing test. We've got all kinds of people trying to evade AI detection for various reasons.

**8:13** · We've got a cat mouse game. I saw um a paper out literally a few days ago that could detect AI content not through um like a statistical representation of the the what tokens likely to be next, but it was looking more at how um basically that humans more randomly go off on on tangents, which is a similar method, but not not the same.

**8:38** · Um Is it analysing podcasters? Is that what you're trying to say?

**8:41** · Yeah, \[laughter\] right.

**8:42** · So yeah, I don't I don't know really, but the again do you don't want to get too deep in the weeds of what is the bot looking for because if you are having a strategy that's based around influence, that is a good thing regardless of whether those other systems exist or not and it you know that that's what they're trying to measure at the end of the day. They go back to like links, right, when Google said oh we're going to do links.

**9:07** · The idea was that the choice was out of your hands, so it was like a democratic vote of who is good or not. It was only because marketers got involved and then focused on the metric that the metric that the measure became less useful. And to me that's what's interesting is I think it's going to be harder.

**9:28** · I won't be as naive as Google the first time around saying impossible, but harder to influence at least base model stuff work because just because of the scale unless we end up with an internet that is mainly just bots talking to each other which feels terribly depressing.

### The agentic web

**9:45** · Yeah.

**9:45** · I mean that is a lot of what I know Sundar Pichai talked about this recently when was the future of agent the agentic web and how there's essentially just going to be this agentic layer for everyone and the actual traffic going around on every website is mostly going to be bots and agents at this point. When that will happen, I don't know, but yeah, it's kind of a depressing future.

**10:09** · I think who wants that, right? Now I want I would like Well, I would.

**10:14** · Yeah, right.

**10:15** · I would like the um the convenience of being able to get agents just to do because like there's too much life happening in my opinion to, you know, just exist now. Um but I don't I don't see why that has to pollute like the web.

**10:33** · I feel like there should at least be like a a free range space for humans that's kind of bot free. Now I'm not saying it has to look like Geocities or anything, but it would be nice if there was just like a a human area for the web. And like I might You know, I think that's possible that will happen in terms of things like if you have spaces like Reddit that work very hard to exclude um bots um which will probably add some kind of friction.

**11:01** · And again it's that's a very challenging thing to do when you get down to it um unless you go down this real ID route of internet stuff which is again not necessarily something I agree with.

**11:12** · Well, that was something uh Martin Split talked about during his session on Jekyll talk but uh I made a little clip earlier earlier today that was \[laughter\] that I don't need an agent to do that for me. Just build your website, right?

**11:26** · That's the the That's the safer version.

**11:28** · Yeah, yeah, yeah, yeah. That was seconds after Martin asked us, Can I swear? And we both went, Yeah, sure. He was like, Okay, here we go. \[laughter\] Um that'll be out on YouTube in in a in a few weeks, folks, so you can go and check that out. But the I think that that is a real thing of like you said the the admin stuff, right? Like oh it's such a pain in the ass to book a Martin used the example of an airport like booking Sorry, booking your flights and stuff like that. You need to upgrade your luggage, need to upgrade your seat, you need to pay for the seat to have extra leg room, how about Oh, you have front row, emergency row, blah There's so many different options.

### Capitalism friction w

**12:01** · Like you could just make this process less of a hassle. And like we're almost like building another thing to get over the fact that a bunch of websites are clunky and unpleasant to use.

**12:11** · capitalism friction, isn't it?

**12:13** · It's capitalism friction.

**12:14** · Yeah.

**12:15** · So, I use the same.

**12:15** · a problem then so somebody can make a solution like yeah.

**12:19** · So, I've used the same argument when people talk about not getting clicks to their website and I've made the argument that websites like e-com websites generally are a bit anti-consumer in the same way that a supermarket puts all the bread and milk at the back of the shop Yep.

**12:35** · and puts all of the high-calorie sweet treats at the counter. They're trying to manipulate you because they're trying to increase their conversion, get you to buy more stuff, look at other stuff that you don't necessarily want.

**12:47** · So, if you could just say sit in your car and send your little robot into supermarket and be like I need these things, go find the best price, these are the brands I want, etc with criteria, they can just whiz in and out and you don't have to deal with any of that. You don't have to by the psychology of the layout and yeah yeah.

**13:01** · So, um I can I can see it but again that I I don't know if I agree with Martin there in terms of the like that's a market pressure to do that, right? When you're when you're working and you're told you need to increase revenue on the website like you do that by adding the sneaky little dark pattern to add your Ryanair luggage, you know, in step 42, right?

**13:27** · Yeah.

**13:27** · I think obviously Martin's talk is about in an ideal world kind of thing, right?

**13:32** · Like you mentioned GeoCities earlier, Martin's example of the Beanie Babies website and like it had personality, look at all this stuff. It's one long page with no like other bits and pieces to it. But it it feels maybe we just have nostalgia just being oldies. We remember the days before the internet, remember the early days of the internet. But like Still wearing my DMOs mission.

**13:55** · Well, exactly.

**13:56** · \[laughter\] There's a real kind of like I feel like we're in this era at the moment, a lot of people are backlash against like you said a lot of modern kind of stuff. But you're not the people that influence that kind of stuff, us being grumpy about this kind of stuff. Even somebody at Google who as he stated at the beginning of this talk not present Google, just speaking as a human being.

**14:19** · \[laughter\] As he proceeded to swear and complain about the Internet. But like you said, it is really driven by revenue at the end of the day, right?

**14:26** · That is us complaining about stuff is not going to change how businesses work, how these models work, how any of that stuff happens.

**14:34** · So yeah.

**14:37** · \[laughter\] I mean, I don't see what has to be like that. It's not like the LLMs are making any money anyway.

**14:41** · No, \[laughter\] that's true. That's true.

**14:43** · Everyone's losing losing what, millions if not billions at this point in the LLM space.

**14:47** · Yeah.

**14:48** · Yeah.

**14:48** · Yeah.

**14:48** · Let's not go down that rabbit hole. \[laughter\] I guess the other bit of research that's been parallel to all of this, and this is what I did my Brighton SEO talk on, was So the Brighton SEO talk was called wiretapping the SERP reverse engineering network data, which I will admit was a title Perplexity suggested to me. So I made the slides myself. I don't do AI slides at all.

### Mark’s brightonSEO talk

**15:15** · And I just gave it slides and I was like, what would be some good names for this? And I was like, oh, that sounds interesting because I'm terrible at coming up with names. And it was about like looking at network data. And I was like, how am I going to get people in a room being like, do you want to come look at Chrome network data with me? There's a couple of interesting things in there. Come on.

**15:34** · So And it was what, 10:00 on a Friday morning.

**15:37** · yeah.

**15:37** · Well, it said 9:30 start block on Friday after the there's like parties on Thursday. So I was surprised like some people came. There was some energy in the room for network data. You know, more more than at the Christmas table anyway. I'll tell you that. \[laughter\] Yeah, my mom checked out like straight away.

**15:57** · Anyway, so yeah, this was about research you can do and anyone can do and it was like approachable like you can do this yourself. You have the tools, especially now with AI.

**16:08** · You don't have to do the painstaking like reading all the stuff yourself. But in a nutshell, when you're doing Google searches, when you're doing ChatGPT prompts, you can watch the network tab and there's uh stuff you can see in what's being sent, what's being received, what's being asked for, names of variables, etc. that give uh you inside information if you like that's not by that I mean not available in the public UI about what's happening.

**16:35** · Uh and I mean that was actually how we discovered the Google exploit a few years ago was was playing around with network data, but I've been doing more and more of this. So it's got to the point where I made a a Chrome extension whenever I'm searching for anything on chat GPT it was downloading all of the network data and then you can put that into something like computer and be like I've seen these things like I'm trying to figure out how it works, what's in this network data and it will produce a little report for you on like these variables do this, these do this.

**17:06** · Then that gives you roots of exploration that's so much faster than it used to be. And the value of this um because I was like how do you explain to you why why you want to do this? Because it's more than just getting a vague idea of how these things work.

**17:22** · Um and I'll while people are listening I'd recommend there's a Chrome extension now called Fan out Fox which is by uh our friend and lovely peer Siganthan Mahanathasan which basically does what I've been describing. It allows you to see the background of what's happening when you do searches on chat GPT.

**17:41** · And one of the things that came up in Siganthan's research was at the moment when you do a prompt in chat GPT and it goes off to do the grounding and again there's various ways it does grounding now uh Peak AI has been doing some really good research there.

**17:59** · So Meta hand yesterday um Tomic Rudski published um some really great stuff about Labrador which we found as well and published three or four months ago. They've done a lot more in-depth research. Labrador is one of the retrieval mechanisms chat GPT has which looks like it's building its own index of the web which is cool. But going back to what um Sirjant found was in that network data, it was sending a time frame in Windows.

### The ChatGPT freshness window

**18:34** · Uh sorry, time frame in Windows. A time frame in days. So it's like a window of days how old a result should be. So the examples Sirjant showed where if for instance you're searching for stock prices, it was saying I want to find information from the last two days.

**18:52** · At the other end of the scale if you were talking about AI chat software reviews, it was saying I want to find things in the last year and it went up to 10 years.

**19:03** · And this is like really interesting to me because there's this whole concept about freshness and query deserves freshness and various methods like there's Google patents that look at um how the average age of um of URLs for specific queries to figure out if they should be updated.

**19:22** · But we've never before had an objective like this is the date range you need to fall in. So if you're making like a content workflow and you can um do these prompts on chat GPT for say like a hundred things around your topic and then you can figure out where those date ranges fall, that's amazing because if you fall outside that date range you get snipped from the pipeline. You might get retrieved but you will not make it into the final mentions, the final citations.

**19:54** · And there's like a million things that are as helpful as this bit of information. So you've probably seen about the grounding stuff as well and you saw that um which was I love this example as well which was uh recommend a good self-help book in chat GPT. And it really surprised me that the results were all from the parametric memory. They're all from training data.

**20:16** · Interesting.

**20:17** · Um I would have thought that would have been a thing chat GPT would have gone off and you've a search for.

**20:22** · I guess self-help like techniques haven't changed that much. Maybe I'm being naive.

**20:27** · probably do, don't they? That's what I thought. Like they get published every year, I guess. There's probably thousands of them, right?

**20:39** · guess so. Yeah.

**20:40** · because you're not going to be able to change that unless you somehow make an imprint on the language graph, right? Which is not a a small a small task. So all these things are giving you 1 2% edges on your competitors that that stack up because they might be wasting their time chasing that or they're not updating their content so that for this topic where you know it needs to be a month old so they're dropping off.

**21:08** · And like to me that's the essence of what optimization is. It's stacking all of these little gains because it's not something someone can just copy either like a listicle.

**21:17** · Cuz if you've been doing that and that's built into your pipeline and you've been um that's how you've been working, all those extra bits of traffic every time you get exposed, there's another brand mention, it's another chance for someone to visit you, link to you, recommend you, do all the um kind of invisible web recommendations like you know you're appearing in WhatsApp group and Slack chats which are almost impossible to track now.

**21:40** · Yeah, and we talked a little bit about that. I remember um Peter Soros's talk from Brighton SEO last year talked about server logs and stuff like that. That is a way to track when people are clicking through from WhatsApp chats and things like that. But a lot of the time, good luck. Like good luck accessing that stuff, good luck like getting you know actual

**22:00** · retrievable usable data for that sort of thing unless you have direct access or you are one of the developers or \[laughter\] a network administrator or something like you have to be pretty uh a senior's maybe the wrong word but have the right kind of access to get that sort of stuff.

**22:15** · Mhm.

**22:16** · You know people like us working in agencies, you're not just going to get server logs for every single client you work with, right? It's never going to be as simple as that.

**22:23** · Server logs are weirdly hard to get of.

**22:25** · Yeah.

**22:26** · Like, it's very rare when I request server logs, someone's just like, sure. When do It's it's always like the road to Mordor to try and get server logs.

**22:36** · remember uh Steven van Wessum's talk again from a couple of Brightons ago, and he opened it with like, who here has tried to get a server log and not been able to get it? And all the hands shot up. I was like, yeah, yeah.

**22:48** · And then one overly confident guy like was like, I get them all the time. I was like, all right, mate. Like, what's your secret?

**22:56** · How do you do that kind of thing? Um but yeah, I think that's that's coming round to the the network data stuff.

### Differences between LLMs

**23:02** · Do you think then when you're thinking about the freshness of ChatGPT, when you're thinking about creating content and things like that, how much do you think and this is going to be a perhaps an impossible question to answer?

**23:15** · Love it.

**23:16** · You're welcome. \[laughter\] How much do you think other LLMs, Perplexity, Claude, Gemini, AI mode, all that kind of stuff, do you think they're working in a similar sort of structure? Is it Is it I had I had a recent conversation on the podcast about whether there's quite a lot of disparity between the results for different LLMs, even, you know, when you take a massive prompt set of data, you still get pretty significant disparity.

**23:47** · \[laughter\] You break get pretty significant disparity between the different platforms. Do you think other platforms are using a similar kind of thing in terms of that time frame and freshness?

**23:58** · I think probably um Gemini or Google's the furthest away in terms of how they work just because of the access to other systems data infrastructure they've got. And we can talk about that as well in terms of of patents. It In terms of the freshness thing, I would strongly suspect uh excuse me.

**24:19** · \[snorts\] I would strongly suspect all of those uh LLMs are using something similar just because one while results vary, one thing we see across LLM results a lot of the time is fresher content um because as part of the grounding process generally I think that makes sense.

**24:43** · If you're going to ground two things and you've got a newer version generally you'll lean on the the old one and it's a very basic does the query deserve freshness? So yeah, if you're looking for some chat about NVIDIA stock prices it makes zero sense to look at something that's five years old.

**25:02** · Um so that's quite it's one of the few things I'd say that's fairly easy to kind of code in if you like as a kick them down this road.

**25:14** · Um yeah so and the disparity in how the models uh and who they mention in the site doesn't surprise me at all because the base models are are quite well very very different um and then all the layers on top in terms of you've got um you know the training that happens after the models actually built itself the post training which is hundreds of thousands of conversations they're all going to be different they're all going to be steering the model differently.

**25:40** · I think they've got different guiding principles as to that post training as well and the people that do it are different people obviously they're done in different places and this was actually interesting that some of the artifacts of speech that make chat GPT recognizable delve for instance apparently were um culturally more used in the people that were doing post training and having conversations with chat GPT.

**26:12** · So it was I believe um like a non-native English speaking country where most of the training was happening and it was just the way English was taught learnt and spoken there differed from say for instance UK English because it's noticeable right when you get a chat GPT answer it doesn't sound like what we are used to in terms of sentence structure, which is why it's so easy, at least at the moment, to be like, yeah, that's that's AI.

**26:38** · So yeah, that that doesn't surprise me, but the the freshness stuff I imagine is is just going to be baked in, yeah?

**26:45** · Yeah. You mentioned patents there. We haven't talked about patents in a little while.

**26:50** · Yeah, I kind of gave up. I did I had my little your patent podcast.

### The SEO Patent Podcast

**26:53** · I had my little SEO patent podcast. It was one of the like experiment not experiments, but I do a bunch of stuff and sometimes things stick and sometimes they don't. And it was it was fairly popular, but it was For the topic, yeah. \[laughter\] Yeah, absolutely. Considering how unbelievably dry it is some of the time.

**27:12** · Well, it was so it was using if you haven't listened to it, it's called the SEO patent podcast. It was using the early version of Google L was Notebook L A.

**27:20** · now called Gemini Notebook, yeah.

**27:22** · Okay.

**27:23** · I'll try and keep up with with Google's See, that's that's how long it's been, man.

**27:27** · \[laughter\] And I think I did it because it was super novel at the time and now it's not so novel.

**27:32** · Yeah.

### AI content fatigue

**27:33** · It's a bit like how when the first AI images came out, I was using them all the time on LinkedIn because there weren't many and I was like, oh, this is so cool. And now I'm just like, oh.

**27:42** · You can't You can't move for AI images, yeah, yeah.

**27:44** · and I feel kind of the same like there's so much of this AI content I've lost all wish to do it. But I do use AI still to look at patents now because it's a really great way to you know, if you've got 20 patents you're interested in, you can dump them into your favorite LLM and be like, give me explain it like I'm five um you know, about this. And there's a couple I've been looking at recently. So uh there is US 11769017B1.

### Google’s patent on AI summaries

**28:17** · Oh.

**28:18** · Yeah, you know that one?

**28:18** · sexy times.

**28:19** · \[laughter\] Which is uh by Google and it's it's just called generative summaries for search results. And I wanted to explore this one because you know, like you were saying at the beginning of the podcast, right? There's a ton of that's said about LLM generation results about AIOs. So it's good to at least get some insight into the research that's happening. I would caveat it like with all patents.

**28:46** · Doesn't mean it's in production. It's just like this is someone that's thought a lot about this problem. That's very qualified to think about this problem. Um and it gets you out of the box of and I see some SEOs fall into this of there's you you have some theory about how search works and then they'll say something like well I can't see how Google would be able to do that.

**29:07** · People underestimate Google a lot I feel.

**29:10** · Well yeah and it's just like okay but it's not your expert area. You've been studying it and you're not like a computer science engineer or like high end math person. So I'm not surprised like I can't figure it out. That's why I read the thing. It's someone smarter than me. It's like here's a bunch of maths that does this and you're like Yeah.

**29:29** · Because just knowing I think what's possible is is helpful. So \[clears throat\] there's two main interesting things and I've been posting on LinkedIn about this which was cuz Google literally tells you um in this patent how it's going about choosing sets of result documents that it uses to generate AI overviews.

### How Google picks sources in AI Overviews

**29:49** · Mm.

**29:49** · Um and they're split into and we've talked about this before query dependent and query independent factors. So it's pretty much what it says on the tin. Query dependent um means it's measured against that one particular query. Query independent means it's a thing that's uh measured against maybe the website in in isolation. So from this patent query dependent factors that um they use to pick results for AIOs are drum roll ranking position.

**30:22** · nice.

**30:22** · So Google's old you know in turn they've already got that big index of of how pages documents rank against queries. That's their first stop. Um they do interestingly look at selection rate for that query which again is the whole nav type thing of when someone types this, which document do they click on? And of course, they look at stuff like location, language for um that topic.

**30:45** · Jean Luca um commented on this when I put it on LinkedIn saying like, oh, well, I've seen, you know, English stuff cited for Spanish queries.

**30:55** · And I was I was saying to him, well, maybe the best content's in English. And it's just been translated. It doesn't doesn't mean it has to come from that language location. It's more like a from what we see, it's like a bias. And you see the same with people also ask as well. So sometimes the generated people also ask queries will be in English even when the country isn't English.

**31:15** · I know we've we've had people email us about that.

**31:18** · Yes, we have. \[laughter\] Um Is it broken? You're like, no, that's actually Google. That's not us.

**31:24** · Uh query independent factors.

**31:27** · So selection rate over multiple queries, Okay.

**31:31** · which is partly actually what the site quality score patent was that we found as well, which is essentially how often is your site being picked over other sites um as as as a whole, which is pretty cool. Uh there's trustworthiness, Mm.

### Build trust with links and freshness

**31:49** · which is very vague. So the patent quotes it as based on author thereof, a domain thereof, and or inbound links.

**32:00** · Okay.

**32:01** · Essentially authorship um the reputation of the domain and links. And I think that's something people miss out when they talk about E-E-A-T a lot. I am always reminding people part of E-E-A-T is links.

**32:14** · Yeah.

**32:15** · It's not just author boxes. Like links are trust.

**32:17** · Yeah.

**32:17** · That's what they would as we as you said before, like that is why PageRank was built is so that other sites can vouch for other sites. It's literally a signal of trust.

**32:27** · foundational.

**32:27** · I want to link to this thing because I think it's good is a signal. Yeah, a direct signal.

**32:33** · Overall \[snorts\] popularity.

**32:35** · Interesting.

**32:35** · Vague mumbling. There was very few details about overall popularity.

**32:39** · surprise, surprise, yeah.

**32:40** · Um, we did see some stuff in the DOJ trial about Chrome popularity data.

**32:45** · Yep.

**32:46** · Um, yeah, I think there's that's very vague, but wouldn't surprise me. Uh, and freshness, and again, quote from the patent, is recency of creation or updating, which again is is pretty straightforward.

**33:02** · Okay.

**33:03** · Uh, so yeah, basically looks familiar to me cuz that's all SEO stuff.

### How citation selection works

**33:11** · Yep.

**33:11** · Um, and then I dug a little bit deeper into the patent because it also talks about how Google, when it's making AI summaries, how it chooses who to cite because again, I've seen examples where websites have powered an AI overview, but then a different website gets the little citation link.

**33:36** · And this was super interesting. So uh, I broke it down into like bullet points from from the patent, right?

**33:41** · Which says Google AI summaries are split into pieces. A piece can be a sentence, a semantically coherent portion of a sentence. I hear the word chunk.

**33:53** · I was about to say yeah, yeah, you're \[laughter\] moving to it. By piece, do you mean chunk?

**33:57** · Uh, or N character or N words span. So yeah, I think that's what some people would refer to as a as a chunk, although again, generally chunking refers to cutoffs when these systems are reading documents of a logical point. So I would argue actually it's not chunking in the way it's it's generally used in discussion, but hey, people love that word. Uh, a candidate started a whole podcast about chunking so yeah.

**34:26** · yeah, I can't listen to it just cuz of the name.

**34:29** · Sorry, Mordy.

**34:30** · Sorry, Mordy. I'm yet to listen to it. It's just too visceral for me. Uh, so next, a candidate page for a link is chosen either from the pages that fed the LLM answer, or, and this was new information to me, or Google running a new search using that piece as a query. So it's broken down the AI its generation into pieces.

**34:55** · And if it can't find something that's matching like one of the pieces that it's made, it does another search for that piece to find other sites. So kind of like a little fan out is is happening in real time during the generation of this. It actually surprised me how much is going on the background so quickly because they take a few seconds to load the AI summaries, but there's a lot happening in the background.

**35:22** · Um basically they're then turned into embeddings and Google runs a pass or fail if the page is a good enough match for that piece of the summary, AI summary they've generated. So what's important there I've picked out is it doesn't mean the best match. So it has its little candidate pool and it has a threshold of I've yeah, I've generated this sentence.

**35:52** · Basically are you saying that same thing that it makes sense for me if someone's interested in that statement for me to link to you. It doesn't have to be verbatim, but is it close enough? And basically the first one it finds, I assume this is for speed reasons where it passes that threshold is just like cool, you got the link.

**36:10** · Yeah. So it's not ranked in terms of like you can control whether you're picked first or whatever.

**36:18** · It's just a yes or no system. It's a binary system, right?

**36:20** · Exactly. So it's yeah, it's not like another ranking cuz I guess that is going to be like exponential amount of computing time it's going to take to do that.

**36:29** · people questioning the next thing is like well, how do I get picked first then? It's like Yeah, so this is really \[clears throat\] interesting. So I was at Search and Stuff Antalya two years ago had a conversation with uh Rishi Bhargava and he was talking to me about the idea of making a tool that scrapes an AI overview and compares your content to what's in the AI overview. And I was like, oh yeah, that generally that sounds like a good idea.

### Optimising for citations

**36:59** · And actually now um that has as that patent described it it would be a potentially a tactic to increase your citation rate because again bearing in mind the generated text likely is not deterministic and might change, Yep.

**37:19** · it still would likely increase your chances of getting a a citation link because you you've matched identically or very close to to that. Yeah. So it was quite an interesting we know he wanted my help build it. I'm really sorry Rishi never got around to doing that.

**37:37** · But yeah, I don't know. It feels more like a a tactic to me than like a strategy for this is a good idea of things we could do, but it would work. I think the the other question is the I I'm not convinced about the value of citations.

**37:53** · Um that's something Tom Kappa who's also most spoken about quite a lot about it's much more valuable to be the big headline recommendation mention from the LLM from the AI overview rather than yeah, you get a tiny little one link out of six on a you know, asterisk six like you the click through rate is going to be low.

**38:19** · At first glance that feels similar to you know, what you've talked about when it comes to and what Chris Green study using also asked was like how closely does your answer match the the query and then kind of how that aligns up.

**38:34** · Deals kind of similar in principle, but because those systems are so different there is like in my brain I was like, oh yeah, that does sound the more I thought about it was like actually that is different because like you said there's so much.

**38:48** · I yeah, the I underestimate how much goes into an AI overview. Like for the record, folks, this is the first time I'm hearing this. I hadn't had time to read the patent yet, so \[laughter\] this is interesting for me as as I'm learning alongside you guys. And when it comes to you know, like you said, citation stuff, I find interesting.

**39:06** · Obviously again, like the the the bad side of it being like, oh, how do you rank higher in the little citation sidebar or whatever? Like is that even the right question you should be asking? It's like probably not. But I do find that interesting where you have this kind of like threshold because often it's it tends to be like you said, you would think you would pick best rather than just first encountered the passes.

**39:30** · I mean, best is difficult, right?

**39:32** · Well, yeah.

**39:33** · Um best is always a difficult question to ask. The um the other thing that raised my eyebrows um Google saying about how they're sending more clicks to the open web, you know, they keep saying that and more with AI overviews. But then when you consider now an AI overview can just be packed with links.

### Clicks, claims and metrics

**39:51** · Yeah.

**39:52** · So even if you have a citation in there, you're still and and say 100% of people click on a AI citation link, it's still probably going to be like one in seven because it's just like seven links in there. So it's still at the best best case scenario um low odds.

**40:13** · I would yeah, because like you said, Google is obsessed with these sort of grandiose statements that don't give you the full picture of like more people are using AI mode than ever before. Like well yeah, we don't have a choice. Like I've brought this up in the podcast many times before. Like more users are using AI overviews. Yeah, you decide when they pop up. \[laughter\] But it's not like I'm oh yes, please give me an AI overview.

**40:35** · And a similar kind of thing of like more clicks are happening. It's like yeah, because there's more links, I guess. I'd be interested to see a comparison of as it'd be an impossible study perhaps, but like click-through rate and the total number of links on a SERP when you add in things like AI views, like you said, instead of having typical page one of just 10 links plus some ads plus a few other bits and pieces, you now have half a dozen to a dozen links in the AI overview, then other stuff on page one as well.

**41:06** · Is it just a matter of more links on page as Google claims equals more clicks?

**41:12** · Like is it as simple as that maybe? I I don't know.

**41:15** · I think so.

**41:16** · Yeah, right?

**41:16** · So um You're just giving people more things to click.

### Navboost and SERP data

**41:19** · \[snorts\] I saw last night, I shared it in our our Slack this morning, um it looks like someone has discovered very similar source of data to the Google export we found, which was they found a whole bunch of variables around nav boost.

**41:34** · And I was going through what they found and there's a lot of the So in the Google warehouse leak from a year or two ago, we we saw we had like Google clicks, Baidu clicks, um things like that.

**41:48** · This has loads of um measurement around things like if the query was resolved by an AI overview, um whether the search was abandoned, whether it was reformulated, and there's two systems there, which is the nav boost, which is the feedback loop for monitoring uh even where people are hovering and what they're hovering over and scrolling to and looking at.

**42:13** · Um and there's uh really specific things like clicks below, which is how many times someone has clicked on a a result below you.

**42:23** · you, yeah.

**42:23** · Yeah, which is super interesting. But also there's the glue system, and glue is the name for the system that essentially decide decides how to, I guess, glue all the different SERP features together. So this search needs video at once an AI overview. And it memorizes the SERP layout and they record what bits, what features people are interacting with.

**42:45** · So it is a little bit tail wags dog, but I guess this is the data they're using to say, well, we put AI overviews A on here, and it looks like people are resolving their questions in a shorter amount of time, and then not clicking. So the there is like I can't remember the exact metric name. I only started reading it last night, but there's like a, you know, a good the mission was accomplished kind of thing with this feature.

**43:11** · So I think that's what the data that gets fed up the chain, so Cinder can be like, yeah, people people love AI overviews. \[laughter\] But like you say, it's so prominent, and you know, there's some sharp edges there.

**43:24** · Yeah, definitely, definitely. Is there anything else you wanted to cover on this episode, Mark? I think that's a lot of a lot of bits and pieces.

### Wrap up and upcoming events

**43:29** · yeah, I think I've kind of vomited enough \[laughter\] stuff at you. But yeah, so I guess it were.

**43:35** · Yeah, this is just all the stuff we're researching internally. This is what's getting fed back into our teams. Um and it's I think it's just super exciting at the moment because like even the network analysis stuff of ChatGPT, it wildly changed over the course of three months. They just completely changed the format, what was being sent. Um when Sir Ganton and I published some stuff um about the results or so it was gone a week later.

**44:01** · So I don't know if literally because the OpenAI team I know as well is outreaching to SEO people for examples of spam. So they are desperately trying to fight spam because it's in the way of them making ungodly amounts of money like Google.

**44:16** · Um but yeah, this is the kind of stuff we're researching, feeding back in and trying to adjust what we're doing to get the best possible results for AI stuff as well as our old blue links, bless them, that we don't see much anymore.

**44:30** · No, no. I haven't said seen a traditional blue link in a little while.

**44:33** · know.

**44:34** · Miss them.

**44:35** · \[laughter and snorts\] Uh I'll put links for everything in the show notes, folks. Go and check out if you want to go and read the pattern in full. Good luck. Have fun with that. Oh, just to like Mark said, use AI to summarize it. It's much easier.

**44:44** · \[laughter\] Uh I'll put links to when your Bright and SEO talk comes out, and that's all public and stuff as well whenever that gets published. And all the other things we talked about, go and check them out in the description down below. Where can we follow you, Mark? What are you up to at the moment? Got any other talks coming up or anything else?

**44:59** · Uh, yes. So, we're at uh Zed Moscom and then we're also at Optimizy in Cambridge, so nice and local for us, just an hour or so down the road.

**45:10** · pop along to that one for sure.

**45:11** · Yeah.

**45:11** · Um, so we're going to be hanging out there and then out to Andrew and the team. They they used to put on loads of events back in the day and then come back. I think it says the second or third one back now. Yeah.

**45:20** · I think 30 yeah, so looking forward. I haven't been there since I think near when Andrew first started that, when he was still fairly new in SEO. Um, so yeah, I'm looking forward to going back there. And then um there's one SEO FOMO meetup, but I think that's sold out now. That's in London in December and then it's next year. The only thing I've got confirmed for next year is Hive MCR, Woo.

**45:46** · which will be I think it's in May.

**45:48** · Mhm.

**45:48** · And that's the what do they call it? The conference that thinks it's a festival. Yeah, I love it. So, looking forward to seeing Charlie um and everyone there.

**45:56** · I think I'll definitely be there helping along, hosting, moderating and various other bits and pieces as well.

**46:01** · Are you moderating again this year?

**46:02** · That's the plan it seems. Yeah, yeah.

**46:04** · Haven't haven't confirmed anything with with Charlie yet, but there's there's been talks.

**46:09** · Charlie, get on it.

**46:10** · \[laughter\] Uh, I know he's working on a new venue and stuff as well apparently, so it's it's a whole big big thing, so yeah, need to have a call with Charlie soon.

**46:18** · Um, and yeah, I had did an episode with Charlie a few weeks ago if you want to go and check out. Kind of touching on a few things we've been talking about, the comparing SEO and GEO tactics, what works and what doesn't work, all that kind of stuff.

**46:29** · And that is the rest of the season is all talking about LLMs and AI search, so stay tuned for more AI search conversations, LLM all even got people like Kyle Roster McGregor coming up probably the week after this episode goes live talking about tracking LLM traffic using GA4, so if you think you might be getting it and you're not tracking it properly, I've got Kyle on the show to teach you how to do it. And I know we've had many conversations about this internally.

**46:54** · I think I talked about it on the show a little while ago of like we had some filters that were working and then weren't working and then Google introduced a new thing and our regex stuff was completely different to what Google was saying with their new AI assistant filters. So if you're as confused as many of us are, stay tuned for my episode with Kyle in a couple of weeks as well.

**47:14** · In the meantime, thanks so much for watching. Thank you for joining me, Mark. Always a pleasure.

**47:17** · Always a pleasure.

**47:18** · See you soon, folks.
