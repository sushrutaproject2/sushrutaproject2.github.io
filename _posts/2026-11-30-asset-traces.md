---
layout: post
title: "Traces of the Suśrutasaṃhitā: From the Nepalese Version to the Vulgate"
author: Dominik Wujastyk
date: 2026-11-30 12:00:00
description: An animated view of every word of the Nepalese version and the vulgate of the Suśrutasaṃhitā, showing what the vulgate kept, altered, added and dropped
tags: SuśrutaProject assets visualization NepaleseVersion Claude
---

This post is one of a series on the items in the [Assets](https://sushrutaproject2.github.io/resources/) menu of this website, which I have written together with Claude.

## The idea

In 2009 Ben Fry made [“The Preservation of Favoured Traces”](https://www.benfry.com/traces/), a visualization of the six editions of Darwin’s _On the Origin of Species_. The whole book is drawn in tiny type, and each passage is coloured by the edition in which it first appeared, so that one can watch the text grow from 1859 to 1872.  I was astonished and deeply impressed when I first discovered this site and always wanted to try something similar for the texts I have worked with, but it was beyond my computing skills. Now, I've been able to reproduce something similar with the help of Claude.ai, and I think the result is interesting and strikingly revealing. 

## The application

The Nepalese version of the _Suśrutasaṃhitā_ and the vulgate invite the same treatment. **[Traces of the Suśrutasaṃhitā](https://sushrutaproject2.github.io/traces/)** draws every word of both texts, all 186 adhyāyas, as a small stroke. Black is Nepalese text that the vulgate kept, saffron is text it altered, vermilion is text it added, and grey-blue is Nepalese text it does not have. Pressing **`Play ⏵`** turns the Nepalese text into the vulgate: the additions grow in and the dropped words fade away.

[![Traces of the Suśrutasaṃhitā, showing the vulgate state and the magnified text of Nidānasthāna 3]({{ site.baseurl }}/assets/img/2026-11-30-traces.png)]({{ site.baseurl }}/traces/)

## What it shows

About a third of the vulgate’s words (35%) have no counterpart in the Nepalese version, and nearly a quarter of the Nepalese words (23%) did not survive into the vulgate. The figures vary a great deal between sthānas and adhyāyas, and the table at the foot of the page sorts the adhyāyas by how much was added or dropped.

- Pointing at the strokes shows the words at that place, with their verse number.
- Clicking opens the passage in a reader below. The reader shows the Nepalese text, the vulgate, or both together as an inline collation.

## How it was made

The two texts are the provisional edition of the Nepalese version and the transcription of Y. T. Ācārya’s 1938 edition, both from the [Saktumiva 2 repository](https://github.com/sushrutaproject1/Sushrutasamhita_Saktumiva2). Each adhyāya was aligned letter by letter, after common orthographic variants such as anusvāra and nasals, b and v, and geminates had been made uniform. A passage that the vulgate moved to another place counts as dropped in one place and added in the other. Where the Nepalese edition rests on a single damaged manuscript, a lacuna shows as text added in the vulgate.

The scripts and a description of the method are published with the page, in the [build README](https://sushrutaproject2.github.io/traces/build/README.md). The page will be rebuilt as the edition advances, and later witnesses can be added as further stages between the two versions.

I specified the visualization, and it was vibe-coded by Claude Opus 5.5 at the end of November 2026.
