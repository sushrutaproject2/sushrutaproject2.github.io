---
layout: post
title: "TEI Author View: Reading and Typing TEI Without the Tags"
author: Dominik Wujastyk
date: 2026-11-29 10:00:00
description: A VS Code and VSCodium extension that shows a TEI file as formatted text, like oXygen's Author mode, and lets one type in it while the markup stays safe
tags: SuśrutaProject assets TEI software Claude
---

This post is one of a series on the items in the [Assets](https://sushrutaproject2.github.io/resources/) menu of this website, which I have written together with Claude.

## The problem

A TEI transcription is not easy to read as XML. In a verse of the _Suśrutasaṃhitā_ the words are interrupted by `<lg>`, `<l>`, `<caesura/>`, `<trailer>` and the anchors of notes, and the text itself can be the smaller part of what is on the screen. Reading a chapter through, or checking a transcription against the manuscript, is slow work in that form.

The oXygen XML Editor answers this with its Author mode, which shows the same file as formatted text, more like a word processor. Those of us who have moved from oXygen to the free editors VS Code and VSCodium missed it. As far as I could find, nothing similar existed for them.

## What it does

[TEI Author View](https://sushrutaproject.github.io/tei-author-view/) adds such a view. With an XML file open, one presses Ctrl+Alt+A, and the file appears beside it laid out as text: verses as verses, headings as headings, and elements such as `<caesura/>`, page breaks and note anchors as small grey labels.

![The XML source of Suśrutasaṃhitā 4.17.35–40 (left) and the same verses in TEI Author View (right)]({{ site.baseurl }}/assets/img/2026-11-29-tei-author-view.png)

- Clicking on a word pops up the name of the element at that point, and the bar at the foot of the window shows its full path, for example `TEI › text › body › div › lg › l`. If the XML is open alongside, its cursor moves to the same place.
- One can type, delete and paste in this view. Each change is written straight into the XML file at that exact place, so the file keeps its own line breaks and indentation. The tags themselves cannot be damaged from here; for changes to the markup, the same key switches back to the XML.
- An empty verse line, `<l/>`, appears as a dotted line that one can type into.
- Notes made with [TEI Scholar](https://sushrutaproject2.github.io/blog/2026/asset-tei-scholar-plugin/) are numbered. Pointing at the number shows the note, and notes can be edited in place.
- The appearance is set by an ordinary CSS stylesheet that uses the names of the TEI elements. A built-in stylesheet covers the common elements, and a project can add its own.

## Using it

TEI Author View works on its own or alongside TEI Scholar. Users of VSCodium can install it from the Open VSX registry by searching the Extensions view for "TEI Author View", and it then updates itself when new versions appear. The source code, release files and instructions are at [github.com/sushrutaproject/tei-author-view](https://github.com/sushrutaproject/tei-author-view). Please post bugs and suggestions to [Issues](https://github.com/sushrutaproject/tei-author-view/issues).

I specified the extension, and it was vibe-coded by Claude Opus 5.5 at the end of November 2026.
