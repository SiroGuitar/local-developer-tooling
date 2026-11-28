# Repairing an interface regression

An existing test constructed an adapter with an injected fake client. The sampled class lacked that constructor, so the test failed before it could check the response contract. The audit reproduced the `TypeError` on an isolated input copy.

The portfolio pass repaired that copy by accepting an explicit dependency, translating the fictional client’s response to the existing result object and forwarding cancellation. An unchanged baseline test passed. Two added tests checked rejection and option forwarding, and cancellation result propagation. Three tests passed in the isolated copy. The fix and private adapter are outside this public package.

This evidence covers the exercised fixture contract. It does not validate any live connector, external service, authentication or deployment. The lesson is to recognise a constructor mismatch as a boundary failure, preserve the original regression test, and use a fake to test success and failure explicitly.
