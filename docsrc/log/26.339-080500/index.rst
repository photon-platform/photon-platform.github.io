:type: log
:date: 26.339-080500
:author: phi ARCHITECT
:categories: release, portal
:tags: photon, publish, orders, studio, foundation
:description: Upgrading photon-platform.github.io and the PHOTON GitHub profile to the Foundation collection-directory layout, integrating studio and photon-platform/orders alongside live federated sister cards.

===============================================================
Modernizing the PHOTON Portal & Integrating Information Orders
===============================================================

Today we aligned ``photon-platform.github.io`` and ``photon-platform/.github`` with the Foundation collection-directory design used on `geometor.com <https://geometor.com>`_ and `phiarchitect.com <https://phiarchitect.com>`_:

- **Homepage & Searchable Directory**: Replaced legacy ``.. postlist::`` scaffolding with Foundation ``collection/showcase.html`` cards on the homepage and faceted ``collection/directory.html`` filtering across all 11 PHOTON repositories.
- **Live Sister Federation + Infrastructure**: Added `photon-platform/orders <https://photon-platform.github.io/orders/>`_ (*Orders Protocol v1.0* — Library of Congress, Dewey 1876, UDC, Ranganathan PMEST, SKOS) to live federated sister cards alongside ``publish``, ``clerk``, ``capture``, ``formulator``, ``engelbart``, and ``nelson``, paired with dedicated dossiers for ``studio``, ``.photon``, ``nvim``, and ``action-deploy-sphinx-gh-pages``.
- **CI & Hygiene**: Upgraded GitHub Actions deployment to ``actions/checkout@v4``, ``action-deploy-sphinx-gh-pages@v20``, and Python ``3.13``, anchored ``/tags`` in ``.gitignore``, and retired empty legacy stubs.
