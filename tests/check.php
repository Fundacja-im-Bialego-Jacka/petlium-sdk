<?php
require __DIR__ . '/../php/src/Client.php';
require __DIR__ . '/../php/src/ApiException.php';

$c = new Petlium\Client();
$filters = ['q' => 'żółć & +', 'has_breeds' => true, 'lang' => 'pl', 'limit' => 1];
$page = $c->listSpecies($filters);
$id = $page['data'][0]['id'];
if ($page['data'][0]['name'] !== 'Pies') throw new Exception();
$c->listSpecies($filters + ['cursor' => $page['next_cursor']]);
$c->getSpecies($id, ['lang' => 'pl']);
$c->listBreeds($id, ['kind' => 'mixed']);
$c->getBreed($id);
$c->listTaxa(['rank' => 'genus']);
$c->getTaxon($id);
if ($c->listBloodGroups($id, ['group_id' => 'a/b'])['evidence_status'] !== 'unknown') throw new Exception();
if ($c->listAnimalColors(['breed_id' => $id, 'category' => 'coat', 'strict' => true])['data'][0]['category'] !== 'coat') throw new Exception();
$profileFilters = ['species_id' => $id, 'lang' => 'pl', 'limit' => 1];
foreach (['listAnimalMeasurements', 'listAnimalSizes', 'listLifeExpectancy', 'listLifeStages', 'listCoatTypes', 'listEyeColors', 'listDistinctiveFeatures'] as $method) {
    $result = $c->$method($profileFilters);
    if ($result['data'][0]['sources'] !== ['fixture'] || $result['next_cursor'] !== 'a+b=/&') throw new Exception();
}
foreach ([429, 302] as $status) {
    try {
        $c->listSpecies();
        throw new Exception('Expected HTTP failure');
    } catch (Petlium\ApiException $e) {
        if ($e->status !== $status || ($status === 429 && $e->retryAfter !== '17')) throw $e;
    }
}
