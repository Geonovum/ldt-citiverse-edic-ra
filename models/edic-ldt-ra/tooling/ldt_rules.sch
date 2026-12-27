<?xml version="1.0" encoding="UTF-8"?>
<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- SPDX-FileCopyrightText: 2026 iLabs Technologies B.V. -->
<!-- LDT custom rules as ISO Schematron over the Open Group ArchiMate Exchange Format 3.1.
     Runs locally via lxml.isoschematron (XSLT 1.0). The EC ITB EIRA validator's `externalSchematron` input takes SAT
     *models*, not Schematron (observed 21 Sept 2026, see README), so this is the client-side form. Rule ids mirror
     rules.py (LDT-S0x = schematron form of LDT-00x). -->
<sch:schema xmlns:sch="http://purl.oclc.org/dsdl/schematron" queryBinding="xslt">
  <sch:title>Generated interoperability layer rules</sch:title>
  <!-- property keys are indirected through propertyDefinitions; resolved inline because XSLT 1.0 match patterns may not use variables -->
  <sch:ns prefix="ex" uri="http://www.opengroup.org/xsd/archimate/3.0/"/>
  <sch:ns prefix="xsi" uri="http://www.w3.org/2001/XMLSchema-instance"/>

  <sch:pattern id="LDT-S01">
    <sch:title>Generated ABBs specialise an upstream ABB, declare an ldt: dct:type and carry a PURI</sch:title>
    <sch:rule context="ex:element[ex:properties/ex:property[@propertyDefinitionRef=//ex:propertyDefinitions/ex:propertyDefinition[ex:name='eira:definitionSource']/@identifier]/ex:value='LDT CitiVERSE EDIC'][ex:properties/ex:property[@propertyDefinitionRef=//ex:propertyDefinitions/ex:propertyDefinition[ex:name='eira:concept']/@identifier]/ex:value='eira:ArchitectureBuildingBlock']">
      <sch:assert test="starts-with(ex:properties/ex:property[@propertyDefinitionRef=//ex:propertyDefinitions/ex:propertyDefinition[ex:name='dct:type']/@identifier]/ex:value, 'ldt:') or (starts-with(ex:properties/ex:property[@propertyDefinitionRef=//ex:propertyDefinitions/ex:propertyDefinition[ex:name='dct:type']/@identifier]/ex:value, 'egovera:') and starts-with(ex:properties/ex:property[@propertyDefinitionRef=//ex:propertyDefinitions/ex:propertyDefinition[ex:name='eira:PURI']/@identifier]/ex:value, 'https://ilabs.ai/id/edic-ldt/'))" id="LDT-S01-a">[LDT-S01] Generated ABB '<sch:value-of select="ex:name"/>' must carry dct:type ldt:, or egovera: (ITB profile) with an EDIC PURI under https://ilabs.ai/id/edic-ldt/ that keeps authorship visible.</sch:assert>
      <sch:assert test="ex:properties/ex:property[@propertyDefinitionRef=//ex:propertyDefinitions/ex:propertyDefinition[ex:name='eira:PURI']/@identifier]/ex:value != ''" id="LDT-S01-b">[LDT-S01] Generated ABB '<sch:value-of select="ex:name"/>' has no eira:PURI.</sch:assert>
      <sch:assert test="count(//ex:relationship[@xsi:type='Specialization'][@source=current()/@identifier]) = 1" id="LDT-S01-c">[LDT-S01] Generated ABB '<sch:value-of select="ex:name"/>' must have exactly one Specialization relationship (found <sch:value-of select="count(//ex:relationship[@xsi:type='Specialization'][@source=current()/@identifier])"/>).</sch:assert>
    </sch:rule>
  </sch:pattern>

  <sch:pattern id="LDT-S02">
    <sch:title>Generated SBBs carry a source pointer</sch:title>
    <sch:rule context="ex:element[@xsi:type='Artifact'][ex:properties/ex:property[@propertyDefinitionRef=//ex:propertyDefinitions/ex:propertyDefinition[ex:name='eira:definitionSource']/@identifier]/ex:value='LDT CitiVERSE EDIC']">
      <sch:assert test="ex:properties/ex:property[@propertyDefinitionRef=//ex:propertyDefinitions/ex:propertyDefinition[ex:name='dct:source']/@identifier]/ex:value != ''" id="LDT-S02-a">[LDT-S02] SBB '<sch:value-of select="ex:name"/>' has no dct:source: a solution building block is only recorded with a pointer to its source.</sch:assert>
    </sch:rule>
  </sch:pattern>

  <sch:pattern id="LDT-S04">
    <sch:title>Five LOST views present</sch:title>
    <sch:rule context="ex:model">
      <sch:assert test="//ex:views/ex:diagrams/ex:view[ex:name='Legal view'] and //ex:views/ex:diagrams/ex:view[ex:name='Organisational view'] and //ex:views/ex:diagrams/ex:view[ex:name='Semantic view'] and //ex:views/ex:diagrams/ex:view[ex:name='Technical view - application'] and //ex:views/ex:diagrams/ex:view[ex:name='Technical view - infrastructure']" id="LDT-S04-a">[LDT-S04] one or more of the five LOST views (Legal, Organisational, Semantic, Technical-application, Technical-infrastructure) is missing.</sch:assert>
    </sch:rule>
  </sch:pattern>
</sch:schema>
