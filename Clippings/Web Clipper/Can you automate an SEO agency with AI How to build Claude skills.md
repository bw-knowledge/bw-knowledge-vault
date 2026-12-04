---
title: "Can you automate an SEO agency with AI How to build Claude skills"
created: 2026-12-04
source: "Telegram file: Can_you_automate_an_SEO_agency_with_AI_How_to_build_Claude_skills.md"
tags:
ContentType: "Article"
captured_via: "Telegram (file)"
captured_at: "2026-12-04T15:37:38.537Z"
---

In summary, automating SEO agency work with AI requires human expertise at the center of the process, not just in the loop, and the most effective implementations combine AI skills and workflows with strategic human judgment, subject matter expertise, and rigorous quality control.

## Suggested Topics

AI-powered SEO automation, Agentic workflows, SEO agency operations

## Matched Topics

[[Generative AI]], [[Prompt Engineering]], [[Large Language Models (LLMs)]], [[Retrieval Augmented Generation (RAG)]], [[Content Production]], [[SEO]], [[Technical SEO]], [[Strategy]]

## Headlines

- **AI can automate SEO tasks, but human expertise must remain central to meaningful agency work.** John Morabito demonstrates that while AI skills can accelerate keyword research and content creation, the strategic thinking, quality control, and subject matter expertise that drive real client results cannot be fully automated.

- **Multi-agent workflows with guardrails produce better SEO outcomes than single AI tools.** Morabito's experiments combining multiple Claude-powered agents (trained on company voice, regulatory requirements, and quality standards) with humanization and scoring systems deliver substantially better results than pressing a button on a generic AI tool.

- **Connecting Claude to your data sources transforms its usefulness for SEO work.** MCPs that link Claude to Google Search Console, email, call recordings, and website data provide the context needed to make AI suggestions actionable and specific to your business.

- **Content pipelines that layer regulatory guardrails, brand voice, and quality scoring prevent AI from producing generic or risky content.** Building client-specific skills trained on brand guidelines, state regulations, and quality rater criteria ensures AI-generated content aligns with business requirements and search quality standards.

- **Subject matter expertise from client interviews remains the irreplaceable ingredient for ranking content.** No automation pipeline can replace the information gain that comes from interviewing clients and subject matter experts to inject first-hand knowledge into AI-generated articles.

## Things

- **People:** John Morabito, Jack Chambers Ward, Charlie Whitworth, Nathan Gotch, Chris Gaile, Matt (SEO.get team)

- **Places:** Winston Digital Marketing, Stellar Rising, New York, Ohio

- **Numbers:** 15 years in SEO; 500% year-over-year traffic increase on Winston site; 80–90% accuracy on keyword research automation reducing 8-hour process to 2 hours; 140 distinct skills built, 30 in regular use; 4 years of call recording history; under 100 outreach emails sent; 2 discovery calls booked; 500 queries analyzed for ranking features; $150 per article pricing discussed

- **Things:** Claude, Claude skills, Pulp Fiction agent characters (CMO agent, writer agent), Screaming Frog, Lemon Squeezy, Fathom, Fixer, interview droid/interview bot, SEO.get, Appify, Open SEO, Google Search Console API, Cloudflare, Ahrefs, SEMrush, Data Studio, BigQuery

- **Concepts:** Human at the center (not just human in the loop), AI guardrails, humanization, context engineering, agentic workflows, multi-agent systems, information gain, EEAT, GEO (Generative Engine Optimization), subject matter expertise, content pipelines, regulatory compliance in AI, query fan-out, MCPs (Model Context Protocol), deliverable standardization vs. flexibility, doorway pages, topical clusters

---

## Full Article

![](https://www.youtube.com/watch?v=Mz_DzUDuY8w)

John Morabito is the founder of Winston Digital Marketing and SVP of Search Innovation at Stellar Rising.  
  
Expect to learn how to automate SEO work using AI, including Claude skills, connectors, and multi-agent workflows. John shares experiments where agents create and publish content from call transcripts and other inputs, driving major traffic growth and increased leads, while stressing the need for human oversight throughout.  
  
\-  
  
00:00 Can AI run an SEO agency?  
01:27 Introduction  
03:38 Welcome, John Morabito  
04:43 Claude Skills Origins  
06:55 The Winston testing lab  
08:49 Agentic blog post creation  
11:02 How traffic leads to results  
15:05 From content to revenue  
18:02 Keeping humans at the centre  
18:40 Agency automation ideas  
23:09 How to align deliverables  
27:16 Maintaining guardrails for AI  
31:45 Local search reality check  
33:47 Use regulations when building AI skills  
35:15 Why agencies still matter  
38:10 Inside the content pipeline  
41:06 Interview your clients to get expertise  
43:59 Skills vs workflows  
46:22 Recommendation: Actionable tip  
48:22 Recommendation: SEO tool  
50:58 Recommendation: Something fun  
53:35 Where to follow John  
54:32 Episode wrap-up  
  
\-  
  
Follow John:  
\- Website: https://www.winstondigitalmarketing.com/  
\- LinkedIn: https://www.linkedin.com/in/john-morabito-29459655/  
\- The new rules of search: https://www.winstondigitalmarketing.com/whitepapers/the-new-rules-of-search/

## Transcript

### Can AI run an SEO agency?

**0:00** · Have you ever wondered how many SEO tasks you could be automating using AI?

**0:04** · Or if you could automate an entire SEO agency using AI?

**0:08** · I know I have. And those are the kind of questions I'm hoping to answer this week. And I'm joined by John Morabito, who will hopefully fill us in with a lot more information about automating SEO using AI.

**0:20** · Wow, we can build a skill for everything and we can just press a button and just train it on these deliverables and we can crank these out really quickly. At first I was like, all right, this is cool. And then I started seeing like substantial rankings and traffic and I actually started getting more leads than the websites ever gotten. So there's a bunch of agents and they're all Pulp Fiction characters. And each of these agents has a job. One of them's the CMO and the CMO basically looks at all of this stuff, puts together a content plan and then passes it off to a writer agent that does all of the writing and then puts that through a passive humanization.

**0:50** · I grew up playing with model trains. So I'm keeping the train on the track and I'm the observer in a lot of this stuff. I don't say this because \[music\] it's general AI wisdom that you should check everything. I say it because I've literally had stuff be like, oh my god, that's horrifically wrong. But realistically, to even know what you're talking about when you present something like a tech audit, you have to be hands-on with that. You have to spend time on the website. You have to sit there and watch Screaming Frog painfully crawl for hours. And you don't have to sit there and watch it like paint dry, but you have to suffer through some pain to really understand what's going on there.

### Introduction

**1:27** · Hello and welcome to this week's episode of Search with Candor. I am Jack Chambers Ward. I'm your host as always.

**1:33** · And this is the podcast where we talk all about AI search. I know we're into the season now. We're three episodes in and we're talking all about AI search in various different forms. The first episode, if you haven't already checked it out, was with Charlie Whitworth talking about what traditional SEO tactics and strategies are still working for GEO and AI search optimization.

**1:55** · The previous episode, episode two, was with Nathan Gotch and we got into a a lot of the statistics about the growth of AI search and how the demand has shifted and the state of the industry at the moment as we head towards the end of 2026. And this week I'm joined by John Morabito. We're going to talk about a lot of automation that we can do in SEO using AI and things like Claude skills and gems and things like that.

**2:18** · It's a really interesting conversation because John has been doing some experiments about basically running agency tasks and having different roles and different agents all working together and communicating with each other. It's a really interesting conversation and I think even if you don't plan to fully automate your agency anytime soon, it's still full of really insightful, interesting topics and ideas that I really learned a lot from John in this episode. If you haven't already, please do like and subscribe.

**2:48** · Like I said, this entire season four of quite a few months now is going to be all about AI and AI search.

**2:56** · So, join me for the ride along in season five. If you want to learn how to use LLMs in your SEO workflows, how people are optimizing for AI search, what we need to worry about, what's changed, all that kind of stuff and the things we've been worrying about in the industry, this is the podcast for you and there'll be new episodes out every single week that you can check out all about how to do AI stuff in SEO, how to optimize for AI search and so many other topics as well.

**3:25** · Without any further ado, here is my conversation with John Morabito about optimizing and automating SEO tasks using AI. My guest has worked in SEO for over 15 years. He's the creator of a Talktrack and the founder of Winston Digital Marketing as well as the senior vice president of search innovation at Stellar Rising, which by the way has won over 30 awards including Search Engine Land's Awards Best SEO Agency. Welcome to Search With Candor, John Morabito.

### Welcome, John Morabito

**3:57** · Thanks so much for having me, Jack.

**3:58** · Pleasure to be here.

**4:00** · Thank you so much for joining me, man. I know we were just having a very fun conversation before we started recording because you've got a pretty spicy topic, a pretty interesting topic for us to discuss. We are now in season 5 and we are talking all about AI search. We're talking all about how people are using AI in SEO.

**4:17** · And I thought your email to me was particularly interesting because as I said to you for for total transparency, I said to you before we started recording, I get a lot of pitches of "Here is how I've automated my entire SEO process and I don't need people to work with anymore."

**4:33** · Yours was slightly different in that I know you've been working a lot with building Claude skills, but also keeping that expertise side of things and keeping it integrated. Obviously, you with so much experience yourself and working with the Stellar Rising team and now what you're doing with Winston. Talk to me a little bit about that initial thought process to experiment with this stuff, think about how you could use Claude skills to automate SEO processes.

### Claude Skills Origins

**4:59** · Yeah.

**4:59** · Um I mean, so it's basically like as soon as Claude came out, we started to recognize the power of of what this could look like and um honestly, at that point, most of the team was still using ChatGPT. So, before Claude came into the picture, we were we were not really even using Claude. I mean, a little bit for some writing and I think I've done a little bit of like data analysis and stuff like that with it.

**5:25** · Um but we very quickly were like, "Wow, we can build a skill for everything and we can just like press a button and like just train it on these deliverables and we can crank these out really quickly."

**5:35** · And I think it was \[clears throat\] not too long that um you know, we started to realize that that was a that was easier said than done and that there was some work to be done in order to make sure it really happened correctly. And in fact that maybe not everything needed to be just a skill. Some things needed to be a plug-in. Some things needed to be a workflow. Some things needed to be done by hand and then fed into AI and then some things needed to, you know, happen the other way around where you use AI and then you do a lot of manual massaging.

**6:06** · And so, um, we've started to then really approach it in a different way, which is I think, um, you know, we'll talk more about it today.

**6:16** · \[laughter\] Yeah, like I said, I've heard a lot of people talk about how they're integrating into process. There's a lot of the conversation I'm having this season are about how we're all integrating various different LLMs into our processes.

**6:29** · Have you found that kind of, I guess the opportunity to experiment and and try different things?

**6:35** · How does that then influence, you know, you coming from 15 years of SEO?

**6:42** · Does that lead you in the direction to experiment a little bit more with the the smaller side of things? Like, you know, I know a lot of people are talking about things like, "Have your own website to experiment with, right?"

**6:52** · Yeah, absolutely.

**6:53** · The classic kind of thing.

**6:54** · Yeah.

**6:54** · Yeah, for sure. So, I'm I'm a big proponent of like practicing what we preach in terms of having your own properties and having hands-on with, um, trying stuff out. I think one of the things that like my own Winston website.

### The Winston testing lab

**7:08** · So, my my day job and 99% of my focus is Stellar Rising, but on the side I've had the opportunity to run, um, you know, like many of us in the SEO space had people come to you like, "Hey, can you help out?" And it just sort of grew into something where eventually I had a handful of people helping me and that's then the last 10 years. So, so Winston's website itself is a place that I get to really try things out. And honestly, even Winston the business is where I get to try things out and move Stellar enables me to move very quickly.

**7:37** · So, I'm not trying to say that we're not moving quickly at Stellar, but but I I can sort of like fall forward faster, that old saying, right? And like I'm really the only one accountable for any mistakes or whatever, and so I get to just kind of throw things into the mix that I've tried out, see how clients react to them, and see how Google reacts to them. So, I think one of the one of the things that I've been playing with a lot lately is just my own website sort of loop. And so, it was I don't know, 3 months ago that I think it was April.

**8:07** · It was in April, somebody uh who I work with like one of one of my freelance clients, and this is again one of these benefits of working with freelance clients is because I don't think I ever would have started thinking like this if I hadn't spoken to this developer.

**8:21** · And in the enterprise space, I can almost guarantee I would never speak to a developer who had this mindset, where she was like, "You know, for one of my smaller business clients, like we're not even using like servers or CMS systems or anything like that. Like I'm just like building them websites and then deploying it directly to Cloudflare and like having workers handle all of the storage and everything like that. Um and just it's like big virtually cheap for some of these folks." And I was like, "Hmm."

### Agentic blog post creation

**8:49** · And so, it was at that point that I moved my Winston site off of WordPress, um completely did like a rebrand of the website using Cloud, Cloud Design, etc. Um and then actually started basically I I built like like honestly, I I like paused and sort of like cringed myself where like I built an agentic workflow um that that automates the creation first of blogs.

**9:17** · Like I picked like kind of like the dumbest thing, if I'm being totally honest, is like I should just make a bunch of blogs. And I'll get to like where I had it start making and doing other cool stuff in a minute. Um but basically, the first thought in the experimentation with Winston was like, "Let me create a blog loop that listens to my Winston calls, my conversations with my team members. I use sometimes my looms of like what I'm giving people feedback on and how I think about like reviewing a particular deliverable.

**9:49** · Um or sometimes I'll just like have like a general idea on something like talking to clients about attribution and how so much more of their organic traffic is now being bucketed as like AI assistant and or direct traffic and thing measurements difficult these days, right? Um and so I was able to just like have a quick conversation with Claude and then throw up a blog based on that.

**10:11** · So the the loop basically looks at all of my calls, generates briefs. Um there is an I you you when we were talking off before we recorded, you mentioned the the sort of um Pulp Fiction reference. So there's a bunch of agents and they're all Pulp Fiction characters. Um each of these agents has a job. One of them's the CMO uh and the CMO basically looks at all of the stuff, puts together a content plan and then passes it off to um a writer agent that does all of the writing. Um and then puts that through a passive humanization.

**10:38** · There's also a skill that looks at It's basically been trained on all of my call transcripts ever. And so I've been recording calls for the last like 4 years and so it's called write like John and so then it helps it to write like John. Um and my my sort of little colloquialisms and stuff like that. Um and then it'll just automatically publish it to the website.

### How traffic leads to results

**11:02** · And so at first I was like, "All right, this is kind of cool." Um and then I started seeing like substantial rankings and traffic and I actually started getting more leads than the website's ever gotten. So I've like started getting more leads from dispensaries. I started getting um you know, leads from other law firms and stuff like that. Um and traffic right now is up like 500% year-over-year on the site. And and even withstanding like all of these uh like couple core updates or at least one core update, two spam updates. Um and it it just keeps getting better.

**11:35** · And I think the reason here is the context as opposed to like like it literally is scaled content. But I don't know if it's abuse. Because because it's good context, right? Um so that's one place that I'm doing some kind of like weird experiments and things like the sort of like letting it fly and see what it does. Um but broadly that's, you know, not where it's at for clients and serious businesses that that have real consequences attached to them.

**12:04** · Yeah, I think that's a a big part of the industry discussion, right? And I appreciate your transparency. You know, you publish so much of the the playbooks you have on the Winston site, right? Of like how this stuff is actually working now it's doing. And I think for me, I think that was the big kind of differentiator when we started having this conversation is some of it works, some of it doesn't, and you're not kind of like trying to oversell the capabilities of a lot of this stuff. Which I think is something a lot of people are very guilty of in this industry.

**12:36** · Unfortunately, this industry is full of people who are, you know, snake oil salesmen and all that kind of stuff, right? Trying to make a quick buck and and, you know, screw over a client here or there. We have been on the recovery end of a quite a few of those things as I'm sure you have as well.

**12:50** · Yeah.

**12:50** · And any good any good agency has been on the end of oh yeah, we had a bad experience with the previous agency kind of thing.

**12:55** · Yeah. Other bad business is good business for us, for sure.

**12:58** · Exactly. Exactly.

**13:00** · \[laughter\] They keep us in business in a way. Um and and for me, I think there's that interesting kind of approach you said there of like start with the blog post and see how it goes.

**13:09** · What have been those kind of I guess the most surprising things for you in terms of that workflow? Did you naturally sort of progress through, you know, starting with content and then think about more technical stuff? Or what was the kind of thought process going through what things you should be automating, what things you've tested, that kind of thing.

**13:27** · For sure. So, I mean, you know, in in the case of the Winston site, it which again is really just an experiment, there there I I sort of forgot to mention it, but there was like a writer agent that was sort of like the content strategist, but then there was also a technical SEO agent, and then another agent that was supposed to be building like service pages. And so, if you look on the site, there's like an incredible number of service pages. As we all know, these work very well from an SEO perspective.

**13:50** · Um and then also looking at some of like because we do a bit of dispensary marketing, um that's a like I'm not advocating for doorway pages, but this is maybe a good place to talk about that, right? Like people search state-specific queries as it relates to cannabis marketing because there are specific legislators. So, they're not like, I need a dispensary agency nationally. Like they're looking for someone that has expertise in their state with the laws.

**14:14** · Um and so, we we're building out, you know, it's building out pages specific to different areas that we that we focus on in states that we've actually serviced clients and have experience around. Um you know, I think the thing where and this is all within the past few weeks. So, I can't really speak to how much it's changed things, but it's fascinating because what I said to my my wife is the source of many of my good ideas.

**14:37** · Um so, they're really her ideas.

**14:38** · love to plan.

**14:39** · Right, yeah.

**14:40** · \[snorts\] Notice how I said that, too. She's the source of my good ideas. No, but it was really it was really she I I was explaining this to her.

**14:48** · Um I was like, "Hey, look, the website's up." And I'm like, "I'm doing this cool loop thing, right?" And it's almost like getting to eat my own dog food in a sense where she was like, "Well, is it making you any money?" I'm like, "Well, there's been some more leads."

**15:02** · Um but like realistically, like no, right? Um and so, then I kind of like this is where it you know, I guess like the sort of like experimentation gets interesting as I was like, "All right, Claude, I want you like these blogs are cool, but we need to make some money." And so, like what are some things that you can do to make me money? I want you to make me $100,000 in the next 3 months.

### From content to revenue

**15:27** · Oh, I'm done, right?

**15:28** · Right. Yeah.

**15:28** · 100 k, saw it.

**15:30** · Well, I mean, I know that sounds insane. But like, we're out here, you know, like we're doing we're doing \[laughter\] It's not beyond the pale. So, I was like, "All right, Claude, like go go go get that." Um and so, to be entirely transparent, which I don't know if your audience or you're going to hate this, but it's like it then started reaching out to podcasts and getting me on podcasts.

**15:51** · Uh-uh.

**15:52** · Yeah, right? But here's the thing, we've only sent like under 100 emails.

**15:56** · So, like and I've also booked two discovery calls as a result of it. So, it's doing half discovery like reaching out for clients, "Hey, these are the issues with your website. This is what we're seeing." The site built its own audit system, so you can like put in your URL and run a little GEO audit with data for SEO and some stuff on the back end and stuff like that. Um so, it it shifted its focus to more of the traditional agency play. So, it's like, "Let's go out and do thought leadership from like a like you know, podcast perspective. Let's go and do outreach."

**16:25** · Uh and then it also started building info products. And so, instead of just like talking about the skills, it now has like a whole product section where you can go and actually buy skill packs.

**16:35** · Um and then I had it basically automate all of that, like going into Lemon Squeezy, setting up the products, doing everything. So, I'm just really I'm like I I grew up playing with model trains. So, I'm just sort of I'm keeping the train on the track and like I'm I'm the observer in a lot of this stuff. Um and I can't say that it's made me a bunch more money yet, but I can say that in terms of experiences that have historically mapped back to money, i.e., podcasts and and getting discovery calls with clients that seem like they're really interested in what we're doing, um it's been able to go off and do that.

**17:05** · So, there is like you know, there is hope that some of these automated workflows can bring real things. But but realistically, coming back to where where we go out and we make money for clients, um you know, I think there really does need to be a lot more human in the loop.

**17:23** · Because if if everything for Winston came crashing down tomorrow, we'd still have a business. Because realistically, as most SEO agencies know, the website like isn't the thing that like brings us the business. It's like it's candy and like clients look at it and like every now and then you can be like, "Look, I rank for this thing." And clients are like, "Wow, cool. You know what you're doing." Um but I think most of the time the inbound leads are not the best. Um and sometimes you know, honestly, like Stella gets a lot of great inbound leads, so I shouldn't I shouldn't like tempt the gods there.

**17:51** · Um because we've done a really good job of getting out there. But like for a for an SMB agency like Winston, like we're we're mostly word of mouth. We do a bit of outreach.

### Keeping humans at the centre

**18:02** · Yada yada yada. So, um you know, that's been more of an experimentation. But what I've what I've really come to learn again is it it's not even like This is one of these like I I think I saw this at some like AI transformation conference. But it's not even human in the loop, it's human at the center. Um but it it it is realistically. Like it it's, you know, I think the human in the loop sort of phrasing gives you this picture of your like Like human in the loop is like what I'm doing at Winston. I'm sitting there and I'm like, "Oh yeah, do this. Do do do Oh yeah, do that. Do that. Do that." Right?

**18:33** · I'm just like I'm just like nudging it. But it takes more oomph than that to do meaningful marketing work, right? Um \[clears throat\] so, I at Stella, we've been looking at these types of like automations and really starting with the process at the beginning.

### Agency automation ideas

**18:48** · Number one, keyword research. And and that's that's a place where with the right inputs, with the right training, um we were able to get to something that was generating our keyword research approach with 80% to 90% sort of like done accuracy. Maybe need to spend a few minutes tweaking it. The process that used to take us 8 hours now takes us two.

**19:13** · Max. And so we can, you know, we can go and we can apply that thinking and we can apply that time somewhere else. Um, you know, what we're not doing is just sort of like pocketing the difference. Ultimately, the the clients are still getting more value and more work. Um, but you know, that is an example of where it was really quick and easy. Monthly reporting we've been working on for like a year.

**19:35** · Um, and so like that's not a place that it's really easy to just press a button automate a report. Monthly reporting is supposed to bring you the why behind the numbers. It's supposed to be a data narrative. It's supposed to unpack like what's happening here and what we can do about it. Um, and so I think these are these are great sort of like opposite ends of the spectrum examples of something that I was able to take our SOP documentation. This is a quick framework for how you should think about this, right?

**20:03** · Take SOP documentation, take gold standard examples of things that I really liked and places that it really worked well. Um, we had literal training videos and step-by-step training guides that were designed for humans that we then provided to AI.

**20:18** · And then we had to have the right connectors in place. Um, but realistically, that you know, that also I think complicates things. So, the first iteration of the skill and I think even the skill today relies on you still going and doing the exports. So, like, you know, you have to go and export all your competitor Ahref or SEMrush and all the all the keywords that they rank for and you'll get your, you know, first-party data and you'll crank that out in there. Uh, and then it really just does kind of that the the the tedious work of putting it together in these categories and put, you know, stuff that AI is really really good at.

**20:49** · Um, especially when you give it sort of a finite, you know, set of keywords to look at. If you were to just be like, "Hey, build me a keyword research for this client." It'd be garbage. Um, so, you know, basically having a process that we felt really good about and then not just handing off the thinking to AI, but having AI do the steps for us is how I think that one became successful.

**21:12** · Um Yeah.

**21:14** · Yeah, like that's a \[snorts\] particular point where, you know, like you said, the the human at the center kind of phrase there.

**21:22** · That is key to I think to a lot of the processes we have when it comes to integrating more tools, whether it's AI-powered or not, the tool is not going to do the work for you. As you said, with reporting being a perfect example of like the conversation we have so many times is you actually pulling the thing from Search Console or whatever and putting it into Data Studio is you know, 20% of the job, whatever it is.

**21:48** · But the actual insights of like what has changed, why is it changing, what does this mean for the industry, what does it mean for us, all that kind of thing is so driven by the hopefully by the brain of the person leading that account, right?

**22:00** · In terms in terms of working in an agency. For me, I think that's a lot of where the kind of the the I guess understanding the limits of where a lot of the AI tool stuff comes from.

**22:12** · Where do you find sort of the the most I guess the most useful applications, the most times that you mentioned keyword research there I think is is a big one a lot of us have been talking about. Have you found, you know, sort of you know, working with a smaller team you're able to get more people to do more work in a in a small amount of time in terms of, you know, audits, crawls, keyword research, competitor research, all that kind of stuff. Or is it still kind of, you know, I want to say bottlenecked, but you still have to have that human at the end of the process.

**22:45** · When it comes to auditing, how much does that kind of like speed up that process?

**22:49** · Yeah.

**22:50** · Um I mean, I think in terms of so so in this you know, a smaller team for context, the Winston, you know, team is like I I like five people right now. Um so it's a much much smaller team. Um, and and really most of them are are not even full-time. So, it's it's a very small nimble team.

**23:08** · Now, in that particular context, we have standards of practice deliverables, but I think like something that I've done in Winston that I would almost never do at Stella is kind of I wouldn't say abandon the idea of every EEAT audit or every onsite competitive analysis, you know, has to look the same.

### How to align deliverables

**23:29** · It's now more about kind of like a lot of the the team are becoming sort of very comfortable in using Claude. So, in the absence of a skill, they're essentially like coming at from almost a new way each time, which then enables them to sometimes hit stuff that maybe the template wouldn't hit. And so, if you're giving if you're giving Co-work, I mean, I want to be pretty specific here cuz it's like this wouldn't happen in Chad.

**23:55** · You could definitely do the stuff in in in um, Claude Co-work, but like specifically we're using a lot of Co-work. So, if you're giving Co-work, like here's an example of a historical deliverable that we've done for onsite competitive analysis. It looks at page templates. It looks at the elements on these templates, and it gives recommendations about um, how your site might be missing these things. So, like you don't have FAQ blocks. You don't have a how to use it on your PDP for beauty. It's going to see everyone else in the beauty category has these things, and you don't.

**24:26** · This is not the type of thing we need to click around three websites for. Like, this is absolutely the type of thing that AI can get pretty good at. Um, and and I also would you know, I I think it it there's a lot of reasons for sort of rigidity of your standard of practice, but at Winston like if my team shows me an onsite competitive analysis that looks nothing like our template, but hits these same principles, and is generated rapidly, but then they

**24:54** · spend their time actually going into the website and making these changes with the client, then that's kind of like a win for everyone. Because like we don't really like sometimes standard practice deliverables get a boring because it's like this passage taught us nothing. But we hit it because it's in the SOP, right? And it's like and my boss would tell me I missed nine slides in the SOP if I didn't do these even though there's nothing to learn. And like this is like part of the problem of standard practice is like kind of like ways of working in agency life.

**25:22** · Um and we can tell our team all we want, well if there's nothing there cut the slide, whatever. You're still going to get slides that are like Uh so Claude won't really generally do that. And so it would just kind of like give you the impactful stuff if it has this general guideline. Um so that's one of the places that, you know, I think we're seeing much more and and also myself.

**25:44** · So my team's doing it at Winston but then one like one of the things that's happened at Winston is like because of the ability to do stuff more rapidly, uh you know, in my free time which I don't have a lot of, I can crank out a tremendous amount of work for for client partners that then I'm the one personally vetting and can feel really good about. So again, coming back to this idea of like I don't necessarily need a particular existing groove, I just need like a business challenge.

**26:15** · A a general gist of where I want to go in the right context and then I need arguably the 15 years of experience to know what good is, right? The taste.

**26:28** · And then and then I can get really far leaning on my AI a fair bit, you know, like there's still and we can get into like, you know, how I prevent it from doing like Claude-isms, right? Like there's a really cool um I posted about it recently on LinkedIn. So if you go to my LinkedIn, you'll see like if you want Claude to stop sounding like Claude, do this. I've been so working that thing like meaning like I use it in everything I do now. I lean on it a lot.

**26:54** · It's a humanizer approach that takes this big study, like the first like big academic study of AI writing and the shape of AI writing and people have probably seen this graph or something like that on on reels. If your reels or your Instagram's infiltrated by marketing stuff like mine, um I kept seeing it and so I went and I grabbed that and and that really that really helps um a lot, too.

### Maintaining guardrails for AI

**27:16** · Yeah, let's get let's get into that, man. I think that's an interesting part of like like you said, not making everything sound the same, the the classic Claudisms, the ChatGPTisms, whatever you want to call it, like Yeah.

**27:28** · How do you have that I guess I guess that like you said, that method you've got, but also to communicate that to clients of like this isn't just a Claude thing that you're going to see if you run the same thing yourself, if that makes sense.

**27:41** · Yeah.

**27:41** · Um I mean, I think so first off, it's it is like literally having some type of skill or guardrail that does a check before something goes out. So, the humanizer skill that I mentioned is is like basically it's a skill and then also a Claude instruction that tells your Claude to then run that every time it puts out something. But realistically, the the the this is I think I come back to the human piece, which is like this is where we come in.

**28:12** · And and this is where every deliverable that you put out really should have some time where you're going through it and you're like you know, making the it's not this, it's that type things a little bit more of like an actual sentence. Um cuz I what I've found is like you can beat a lot of that out of it, but ultimately you're still going to want to go in and give it some of your voice.

**28:32** · Now, in terms of your voice, um you know, as I mentioned before, I think, right? Like I I have a skill that is trained on my voice. And so, that's something that you can do, too. And and if you have, you know, let's say like a Fathom or Fathom's great. It's it's free. You can get a lot of value out of it. Um I now use Fixer.

**28:50** · We we use Fathom here at Gander for the love.

**28:53** · Yeah.

**28:53** · So, I use Fathom People are like, "Why do you have two note takers?" And so, I have Fathom and I have Fixer. So, Fathom is connected. Fixer just released an MCP, so we'll see if how Fathom sticks around for me, but I use Fixer because it also sorts and categorizes my emails. That's another sort of like If you're someone like me that gets literally hundreds of emails per day, having them automatically sorted by like to respond and FYI, it's it's amazing.

**29:16** · So, Fixer is, you know, I know I'm supposed to give a tip at the end, so I'm dropping some some tool recommendations out here, too, right?

**29:23** · We'll build up to the big one at the end. So, um Yeah, so basically, taking all of your call recordings and then creating a skill that looks at how you talk is, I think, one of the best ways. How you write, too, you know, looking at all your emails.

**29:37** · These can be ways that I would then apply that to your deliverables. So, you could have a guardrail skill that then runs at the end of every deliverable and takes some of your thinking and applying it. Now, that's that's also one of the ways that we've started to This is, again, a newer thing, but take some of like finding myself giving the same feedback in certain places, I've actually started to put that into what I'm calling like the the guardrail delivery guardrail skill that is sort of a summation of all of my feedback across my team, which is like all of my Looms and all of my emails back to folks.

**30:08** · That kind of like you know, those things as a leader that you tend to like, "Okay, we should try to like give the why behind this metric." And we should never just, you know, show that traffic's down. We should try to explain why traffic's down. Are these things that are like core to the way that we work, right?

**30:23** · Like, you don't have to keep repeating those things. And also, you don't have to keep repeating them to Claude. And Claude, you don't really want to rely on Claude's memory that you told it not to do that in some other chat 3 months ago.

**30:33** · Um So, you know, having these skills that basically summarize everything that you kind of tend to want to give it and then running that in collaboration with a humanizer skill, or sort of guardrail skill that looks for the types of things that like you don't want to see, like don't put charts this way, put them this way, or don't put this type of chart for this, do this type of chart for that.

**30:53** · Um and then from there, you start to go from something that is very general and now has a really strategic layer of like you put into it, which is like what we're trying to do. And then still I would advocate that when it comes out of the other side, you still need to put you into it by manually looking at it, by massaging it, by by feeling good about every slide that's in that deck or that presentation.

**31:15** · Um and look, I'll be honest, too, like I like I can say that you want to do that because I'll be the honest one that says like I've definitely thrown a slide up in front of a prospective client or maybe even an active client, what the hell is this thing?

**31:31** · What \[laughter\] is this?

**31:33** · Like, oh, no. And so like it happens if you're moving too quick sometimes and you don't catch everything. And so it's I don't say this because it's like general AI wisdom that you should check everything. Like I say it because I've literally had stuff be like, oh my god, that's heretically wrong. Um so, you want to build these things in and sort of beat it out of a clock.

### Local search reality check

**31:56** · Yeah, I think that's a a really good point. And I want to I want to pull on something you mentioned earlier as well, like the the nature of working with something like the cannabis industry with dispensaries and stuff like that. You mentioned like state-specific regulations and things like that.

**32:09** · Obviously, little bit different here in the UK. I know it is a is a much wider problem for you guys in the US. I know you being in New York, John, like that will change. You move a few miles west and suddenly it's completely different rules, like completely different regulations. And I know we had this conversation a little while ago when uh at for our tool also asked, we talked about we got some inquiries of like, how do I make a general US inquiry?

**32:37** · And Mark literally does the support chats as well. Yes, we literally have a founder do our support chats. Was like, there's no such thing as somebody searching from the US. Like, you are you are somewhere.

**32:49** · Whether you like it or not, you are somewhere and search is personalized to you where you are. And so many people are like, "Oh, I don't want it to be from New York. I don't want it to be from Manhattan, Brooklyn, whatever." I was like, "Tough. You are there and that's where you're searching." So, I guess my thinking and and pulling on that thread you mentioned for the the more of the kind of local I guess the local stuff for the dispensaries.

**33:14** · How do you make sure those kind of things are I said those guardrails, right? From a legal perspective, from a regulatory perspective, all that kind of stuff. I know I've had those conversations with clients for of like, "Okay, this industry have these specific regulations and to understand that." Do you have those kind of conversations with clients where you're thinking of, you know, do you have internal documents I can process and understand? Do you have you know, how transparent do they have to be with you to get the best out of it? And then those kind of conversations. Does that make sense?

**33:45** · Yeah, absolutely.

### Use regulations when building AI skills

**33:47** · Um and this is another place that I would I would reach for a skill. So, they actually started um so I'm thinking of one of them. We have we have a big MSO. Um so that's a multi-state um dispensary.

**34:00** · And then they operate in Ohio as one of their states and Ohio is like really strict. Um their other states you can basically say most things and so we don't have to get too careful about it, but Ohio is like like your regular that's like pharma level regulation. And so they built a custom GPT that was trained on a lot like so they kind of started it off.

**34:18** · Um so I give credit where credit's due, but essentially we've been onboarded the brains of that custom GPT, all the knowledge that it had, into a skill that's part of a content pipeline that we actually built out for that particular client.

**34:34** · Um You know, the content pipelines as an aside are something that I think is another great use case where anyone can just like plug in a write me an article about this, but then having like a really cool like sequence of things that happens is interesting, but I would say that um yeah, so like that that regulatory piece is an important one and we build that into essentially the client-specific writer.

**34:57** · So, for each client, we have a writer trained on their brand voice and then any sort of like specific brand guidelines and then that would fall under one of those like sort of like basically like context files that's in the skill that would speak to any particular state regulation or anything like that.

**35:14** · Yeah, I think that totally makes sense and I think I like I said, I think you've run into a lot of that stuff where you know, the transparency between you and the client, obviously that rapport or that communication is such a key part of that relationship.

### Why agencies still matter

**35:30** · Have you had any issues even sort of discussing this kind of topic with a client, you know, compared to the kind of conversation you would have at Stella versus Winston or you know, from previous experience?

**35:41** · Do has a client ever come back and been like, right, but I could just run the AI myself, right? Why would Oh god, yeah.

**35:47** · Why would I need you in that process?

**35:49** · Why should I pay agency rates if I can just run an AI myself kind of thing?

**35:53** · Yeah, for sure. I mean, so so at Stella what I would say we're encountering is more nuanced because I think a lot of people that we encounter, thank god, get it and they're not sort of like trying to push content

**36:16** · as like a as a service like down, you know, like in terms of the the pricing, um but we have encountered that in certain pockets and and it's interesting because incidentally, the same places we're encountering some of those uh uh economic pressure, shall we say, predicated by exactly what you're saying, which is like, "We can just press a button. Why are we going to pay you a lot of money to do this? We can press a button."

**36:40** · Um are the same folks that are asking like, "Well, do we have to be worried about like scaling content very quickly on our site? Like, does like Google have any like beef with that?"

**36:50** · Yeah.

**36:51** · Um \[laughter\] especially this stuff, especially when we're trying to push the price of the content down to the floor and we're we're forsaking the strategic piece. And so, that is a place that we've had to have some pretty open and frank conversations about like what Google expects out of content and what it means to realistically inject AI content with subject matter expertise and information gain. Like, we can't with with AI answering every basic question out there, the only currency we have left to sort of trade on is like net new information.

**37:23** · And like, the AI can't give you that. It can help you construct that. It can help you call that. It can help you write that beautiful way it is. But like, you need to give that to the AI to then generate something that's meaningful.

**37:36** · And that's why I think the Winston stuff's working. So, those have been the stellar conversations. In in in Winston, it's more exactly that. Like, "Hey, we've you know, we can just like I've literally had a client say exactly that where I kid you not, we charge $150 per article. So, he was like, "I don't want to pay this $150 per article. I could just press the button myself." Um traffic factor feeding for him, by the way. Um but you know, um and so like, honestly, for him, I'm still working on him.

**38:08** · Um and and I have but I have I think I have an answer because what what I've built actually um I'll kind of describe it. I just I just sort of built it recently.

### Inside the content pipeline

**38:20** · We built a content pipeline. And this content pipeline, I know it sounds cringey, I'll I'll I'll call it cringey there, too. But essentially, it's it starts off with a brief and the brief does market news, content harmony, right?

**38:36** · Like sort of like that same sort of deal. Go out, analyze the top 20 search results, extract entities, what are the most common, does a little what are your tool does, people also ask, right? Like sort of the whole the whole kitten caboodle there in a brief. Take that brief, passes it off to a draft, then there's a step that does all the internal linking, so it's trained on everything that's on the website and what we're trying to link you from a product perspective and that's a distinct step. We're in this content tool, we actually have like a dashboard where you can see the piece moving through each step and you can see the results of that.

**39:04** · There's a brand voice step, there's a humanizer step, and there's a GEO scorecard where what we did was we basically um TEO SEO, just call it TEO cuz everyone wants to hear GEO. Um clients, GEO GEO GEO, we sell GEO. Buy the GEO. Um so so it basically looks at Google helpful quality rater like quality rater's guidelines, Google helpful content update information and the feedback that they gave us in the direction that they gave us.

**39:32** · Um it looks at the leaks, debate me on whether or not you think that's valuable, I think it's cool. Um and then also looks at the ChatGPT leak that was recently published by Metahan, who's like the homie as it relates to the GEO stuff. Oh, yeah.

**39:46** · And does this scoring system of like what it basically like a probability that this is going to like go out and rank. And if it doesn't meet a certain score, it kicks it back to the writer and just keeps writing it until it meets a high enough scoring that it's going to sort of like predictably go out and rank. I also then train that on a bunch of revision loops or sort of like it as well as taking a look at like what ranks for about 500 queries, which is a ridiculously small pool.

**40:13** · I want to go build something that looks at like a million queries, but like looked at like 500 queries, what ranks in the top, what are the sort of notable features of these types of articles, looked at another set of queries that ranked but like 90 through 100, what are the features here, like what does relevance look like?

**40:31** · Um and then ultimately puts out the final article.

**40:35** · And so I can bring that and be like, you can push a button, but you can't do that, bro. Like don't tell me \[laughter\] you can do that. Like you don't even know half the stuff I just say. So like that that's what that's what I think we can continue to sell, right? Like we have to and whether or not you agree or think my approach or strategy is cool or whatever.

**40:58** · You you can't just be like we use you know, we do it better, right? Like you have to have some sort of like sequence of events and reason that you're doing things. I would argue what's missing from my pipeline and probably the most important piece would be like subject matter expertise.

### Interview your clients to get expertise

**41:13** · Like can we get on the phone with your team?

**41:16** · Um so another tool that I I've not used it yet because I've just been doing it manually, but I think it's totally rad. It's called uh interview bot or interview droid. I I think it's interview droid.

**41:27** · Um but the idea is that it you can set up like an agentic interview for your subject matter experts and it will call them and ask them questions and then you can use those recordings to enrich your article. This idea of interviewing your subject matter experts for each article, if you could find the time to do it, every article would rank amazingly. Um yeah, I'm serious. Like you have like a 30-minute interview, right? Um if we were to take this conversation and then turn it into how to automate your agency and put it on a blog, I bet it'd do okay. Um because it's the it's the actual expertise in there.

**41:58** · So I would say that my, you know, I can go back to him and say this is a pretty cool pipeline. It's easier I'm sorry, it's better than you pushing the easy button. Um here's how we could make it even better.

**42:09** · Does that I of answer your question?

**42:11** · Yeah, yeah. I think you just you nailed it right at the end there. I think there's that kind of the there's there's no way you could be doing that. Like I think a lot of people feel like it is the oh, I just press the button and it and it kind of works kind of thing. But for me that is really where a lot of that expertise comes from. And we talk about it so much in our digital PR team and we talk about it so much, you know, when it comes to content and things like that.

**42:36** · Why I do this podcast is talking to experts and obviously I'm gaining knowledge, but we're sharing knowledge with the listeners and the viewers and all that kind of stuff as well. And I think for me that is where a lot of the as much as Google's talked about the non-commodity commodity content stuff, right? They talked about EAT, the frameworks you mentioned earlier, John. Like those bringing first-hand experience, real-world expertise, all that kind of stuff. Everything we've been talking about for the last 40 minutes is also relevant from the client side of things as well.

**43:08** · Yeah.

**43:08** · So understanding where you can pull that in and yeah, yeah. I think that that's a that's a big conversation, you know, we're having with what to do with these kind of podcast conversations. Turning them into like you said, to blog posts and and things like that and and having that kind of it's almost guest posting in a way, kind of of like, "Hey, we've got John from Winston and Stellar SEO in here. He's talking about this thing." Kind of you we'll we'll link back to you. All this kind of stuff, right?

**43:36** · But it feels genuine. Feels it you know, we're not you know, there's no BS here.

**43:42** · In the same way that you approached the cloud skill thing is like I'm being honest here. Here's how we do it. If you want to go and do it yourself, be my guest, but I've kind of already done it for you. So why would you why would you take the time, right?

**43:55** · \[laughter\] Yeah.

**43:57** · Yeah, yeah.

### Skills vs workflows

**43:59** · Well, I mean I think you know, I would I said like that because I think even if I had all of like if I had a I don't have a perfect process workflow or skill for everything we do yet. So again, I'm not trying to front. We just have a handful of them. I actually pulled some stats at least in terms I don't I like I've built 140 distinct skills or \[laughter\] a template.

**44:23** · Um and realistically only about 30 of them are actually like in regular use according to my client. And so I think yeah, you know, like there's there's there's a lot of you have to try a lot.

**44:34** · This isn't something where we're going to just get it on the first go. I think the reason I paused is because even if I could pass off all 30 that work perfectly to the entire SEO community, I think what makes them good is the custom context of my team, my agency, my client, my business, my people. And that's what I would encourage everyone to think about how they bring it, right?

**44:54** · Like you don't you're not going to um some dude on LinkedIn who's like comment skill, right? Is not going to revolutionize your agency. Um is is tempting as it sounds and I've fallen for it too. I wonder what's in there. Maybe it can save me a lot of time, right? Like you can I promise you listeners, you can build a better skill and a better plugin and a better system.

**45:18** · Um you know, one one I guess one sort of like big discovery that we had if you will. Um and I I'll credit Chris Gaile as our director with this one at Stellar Rising. And he's like, you know, I what I'm seeing and what I'm thinking is that we're not really aiming to build skills here. We're aiming to build workflows that are powered by skills. And so again, if you're thinking that like a a singular skill can generally replace something as complex as like a technical SEO audit, um not really what we're seeing.

**45:45** · It's more that you can sort of assemble maybe your findings or maybe you can put together the executive summary and like there's a skill for that and there's a skill for this or there's a skill for that. But realistically to even know what you're talking about when you present something like a tech audit, you have to be hands-on with that. You have to spend time on the website. You have to sit there and watch Screaming Frog patiently crawl for hours. And I don't have to sit there and watch it like paint dry, but like you have to you got to you have to, you know, suffer through some pain to really to really understand what's going on there. So, yeah, it's um it's really about the custom piece.

**46:20** · Absolutely.

**46:20** · Absolutely.

### Recommendation: Actionable tip

**46:22** · Well, let's get into and wrap things up with some recommendations. Sorry, John.

**46:26** · And I know you've hinted at a couple of examples of tools you've been using. But we'll get into the actual tip first of all. So, if there is something just one thing I know you've got 270-plus examples of things for people to go and do. What is one thing you think people should start doing today?

**46:44** · Um I think if you're not already connect like for me it was a little nerve-racking to start really maybe not nerve-racking, but I was like, "Do I really want to connect Claude to like my email? Do I really want to like give it that level of context?" And I think for me connecting my email, my call recordings, my Asana, just like

**47:07** · literally having Claude at the center of everything that I do um from a connectivity standpoint powers the tool to then have greater context that makes it more valuable.

**47:20** · Um and so I think, you know, I guess from like from like a a tactical perspective, right? It's it's really look at like your setup and how, you know, what MCPs you're you're connecting and um you know, search search high and wide for MCPs that give you the data like Appify the software tool, but also kind of like Appify and and SEO data for SEO and even Open SEO which to an extent um are all great and cheap ways to make your Claude better at doing this type of stuff.

**47:49** · So, definitely don't rely on Claude's like native capability to crawl a website or give you keyword volume or we're assuming the audience knows basic stuff like that. But um but yeah, you you you need to you know, think about your setup and I would say um be a little bit bold and and maybe just trusting that they have security in these places and connecting a bunch of stuff and and see how it goes.

**48:14** · Um yeah, I'm definitely security's not my bag.

**48:17** · \[laughter\] Well, we'll we'll we'll avoid some security recommendations. Let's move on to tools and software. Uh something that you think deserves a little bit of shine. You mentioned a couple of AI note takers and a couple of other bits and pieces. What else is in your sort of like daily workflow that you'd recommend that you don't think people know about?

### Recommendation: SEO tool

**48:34** · Yeah, um so I'll give I'll give a shout out to SEO get. It's basically like a a it's like a API. Uh they basically pull in the Google Search Console API. It's a dashboard.

**48:47** · You can see all of your clients in one easy place. I didn't even realize this until recently, but if you're an agency like us that has multiple client like uh GSC profiles, you can connect them all so you can have like this one holistic dashboard that you can see all of your clients. It's like pretty amazing.

**49:02** · Um and for me there's probably 50 million ways you can connect your Google Search Console data via MCP, but this one provide proves to be very easy. Um and so it's like how I'm getting Google Search Console data into my cloud. Um it's like 29 bucks a month and it's like flat rate. And so it's like you can just have like a bajillion clients in there. You can add a bajillion people. It's ridiculously cost-effective. It's got these really cool sort of um like topical clusters and keyword clusters so you can cluster pages and and look at like trends across those.

**49:34** · So it's um like most people who are doing a lot of cloud stuff would be like, "I could build that in cloud and stuff.

**49:40** · It's cool. Go do that. Whatever." I pay 29 bucks a month. And um you know, it's like so it's it's just a really cool like UI for engaging with um Search Console data. I would say the one last thing that I think it does that I've not really come across elsewhere is you can pay them a little extra.

**49:56** · Um you can you can log more than 16 months of data, so they'll handle all that stuff. Again, if you're not super technical and you don't want to deal with like setting up a Google Cloud instance and and you know big query and everything like that, you can just pay these guys and they'll log your Search Console data in perpetuity. Uh and then the other piece is they also are pulling in the page reports via API.

**50:13** · So, if you like have like 100,000 pages crawled but not indexed want to know literally every single page there cuz you want to like go build a site map or something like that, it will over time hit 1,000 pages per day and then build an index of all of the pages across your website and their indexing status and then you can actually get the full download not limited by that thousand a row limit in GSC. It basically it gets you over row limits. Um the very cool for 29 bucks.

**50:40** · That is a delight. Yeah, you know the first person to mention this here gets a shoutout to Matt and the team over there. They do some great work there. Uh we know those guys and like yeah, the getting past the thousand row limit is such a big deal and then data warehousing like you said also such a big deal. Makes such a big difference.

**50:56** · Absolutely.

### Recommendation: Something fun

**50:58** · Last but not least, John, what have you been enjoying recently? Not SEO related, not work related. What have you been enjoying that you'd recommend for other people to check out? So, all this and \[laughter\] I I think I'm beginning to finally achieve a goal. At the beginning of all this automation stuff, I was like, you know, I'm not really that technical. I just want to go play more guitar. Uh like I'm trying Hey, nice.

**51:21** · so that I can just like show off and play guitar. And that's what I've been doing. I've been um not not that much, but um but yeah, I've I've picked up playing guitar again a little bit. Um and so that's what I was doing in my free time.

**51:35** · Excellent. Well, good the AI crept in there and I was like I played with you know, and I was like, oh, wow, and like just like such garbage. Um and so it's it's really it's interesting as a musician having this experience of like I think I feel I have no qualms about AI content as you've heard.

**51:55** · And I I I just couldn't get with like what writers were feeling, but as a musician, I'm like, "Oh, this is the devil. This is evil. So bad. There's no soul in this." But it's pretty cool how I can go from little idea to fully fleshed song in like 2 minutes. And so, been playing with that a little bit. So, not work-related, but I guess kind of a but more more I like I like learning old songs and stuff. That's what I do.

**52:18** · Nice. What just to wrap up, what kind of genres do you like?

**52:21** · I'm a bass player myself, so I Oh, yeah. So, like I just learned how to play uh Hum Stars. Like I like I like um just a lot of like early '90s indie grunge, that type of stuff. That's why I like Nirvana. I play some Foo Fighters songs.

**52:36** · Nice.

**52:37** · I don't like really cliche stuff for people that learn guitar as an example. And then um I also I'm really into like which you guys haven't made in the UK. I'm really into like dub reggae. And so, um My dad is a huge dub reggae guy. I grew up on a lot of dub stuff, yeah. Yeah.

**52:55** · So, I I I like I start I sort of set this goal that I wanted to learn how to play I've always played rhythm guitar.

**53:01** · And to spend like the guy I used to play in bands and the Perennials and Weekend Dads if you want to go look them up. Uh and so, like I I used to just like play rhythm guitar and jump around the stage and stuff like that. And I never really learned how to play lead. And so, in my late 30s, I'm like, "You know, I'd like to like actually like go back to learning more about scales and like actually playing some lead stuff." And so, like playing lead over dub is really fun cuz it's very slow and easy. And you have the \[laughter\] You have the the safety net of all the delay and and reverb to make it sound cool pretty much no matter what you do.

**53:31** · So, been having fun with that.

**53:34** · Great show, man. Great show. Thank you so much for joining me. It's been a pleasure to pick your brains about cloud skills and all other kinds of fun stuff. Really appreciate you coming on, John.

### Where to follow John

**53:43** · Thank you so much for the opportunity.

**53:46** · Where can people find you? Where can people follow you? What are the best places to keep up with what you're doing?

**53:50** · So, you can find me on Twitter, @jammasterbeato SEO.

**53:55** · Also on LinkedIn, I I post some stuff there. And And if you're looking for I posted recently a skill sort of like reference to a Claude thing to uh a a Claude skill that you can run this prompt and it will automatically install the skill that helps humanize your content. So, maybe go grab that. Um but um if you're looking to maybe work with you know, Stella, reach out. Um Stellar Rising website. And um same thing with Winston.

**54:19** · Amazing. Thank you so much, man. I'll put links for everything in the show notes. Folks, go and check out John, what the guys are doing at Stellar Rising and Winston. And thank you again, John. Been a pleasure.

**54:26** · Thank you so much.

### Episode wrap-up

**54:32** · And that wraps up this episode. I hope you enjoyed my conversation with John as much as I did. Please do go and check out what he's doing with Winston and all the cool interesting experiments. Next week, I'll be joined by Andre P.T. and we'll be talking how to debunk some AI search myths.

**54:48** · There's plenty of misinformation going around as I'm sure you've probably encountered on social media and YouTube and all the other places. And Andre brings some really interesting topics for us to discuss and debunk some really common misconceptions and myths around AI search. The following week after that, I'll be joined by Chris Walsh and we'll be talking all about how AI and agents are shaping e-commerce. They did a really interesting study over at IDHL where Chris works.

**55:15** · And it's a really interesting topic about how demand has shifted, how people are searching has changed, and what it means for us as SEOs, especially if you're working in e-commerce. I highly recommend you check out that episode as well. Thank you so much for watching and listening all the way to the end of the episode. I really really appreciate you guys who stay all the way until the end.

**55:35** · And like I said, I'll see you next week when I'm joined by Andre PT, and in 2 weeks when I'm joined by Chris Walsh. Thank you very much, and I'll see you then.
