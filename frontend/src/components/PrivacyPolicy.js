import React from 'react';

const PrivacyPolicy = () => {
  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-white rounded-lg shadow-sm p-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-8">Privacy Policy</h1>
          
          <div className="prose prose-gray max-w-none">
            <p className="text-sm text-gray-600 mb-6">
              <strong>Effective Date:</strong> {new Date().toLocaleDateString()}
            </p>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">1. Introduction</h2>
              <p className="text-gray-700 mb-4">
                ZIP Territory Pro ("we," "our," or "us") operates the ZIP Territory Pro platform that provides 
                social media content generation and management services for real estate professionals. This Privacy 
                Policy explains how we collect, use, disclose, and safeguard your information when you use our service.
              </p>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">2. Information We Collect</h2>
              
              <h3 className="text-lg font-medium text-gray-900 mb-2">Account Information</h3>
              <ul className="list-disc pl-6 mb-4 text-gray-700">
                <li>Email address and password</li>
                <li>First and last name</li>
                <li>Real estate territory information (ZIP codes)</li>
              </ul>

              <h3 className="text-lg font-medium text-gray-900 mb-2">Social Media Integration</h3>
              <ul className="list-disc pl-6 mb-4 text-gray-700">
                <li>Instagram profile information (username, account type)</li>
                <li>Access tokens for posting to your connected social media accounts</li>
                <li>Content you generate and post through our platform</li>
              </ul>

              <h3 className="text-lg font-medium text-gray-900 mb-2">Usage Information</h3>
              <ul className="list-disc pl-6 mb-4 text-gray-700">
                <li>Content generation history and preferences</li>
                <li>Platform usage analytics</li>
                <li>Device and browser information</li>
              </ul>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">3. How We Use Your Information</h2>
              <ul className="list-disc pl-6 mb-4 text-gray-700">
                <li><strong>Service Provision:</strong> To generate personalized social media content based on your territory</li>
                <li><strong>Social Media Integration:</strong> To post content directly to your connected social media accounts</li>
                <li><strong>Account Management:</strong> To maintain your account and provide customer support</li>
                <li><strong>Platform Improvement:</strong> To analyze usage patterns and improve our services</li>
                <li><strong>Communication:</strong> To send you service-related updates and notifications</li>
              </ul>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">4. Information Sharing and Disclosure</h2>
              <p className="text-gray-700 mb-4">
                We do not sell, trade, or otherwise transfer your personal information to third parties except in the following circumstances:
              </p>
              <ul className="list-disc pl-6 mb-4 text-gray-700">
                <li><strong>Social Media Platforms:</strong> When you authorize us to post content to your social media accounts</li>
                <li><strong>Service Providers:</strong> With trusted third parties who assist in operating our platform (hosting, analytics)</li>
                <li><strong>Legal Requirements:</strong> When required by law or to protect our rights and safety</li>
                <li><strong>Business Transfers:</strong> In connection with a merger, acquisition, or sale of assets</li>
              </ul>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">5. Data Security</h2>
              <p className="text-gray-700 mb-4">
                We implement appropriate security measures to protect your personal information:
              </p>
              <ul className="list-disc pl-6 mb-4 text-gray-700">
                <li>Encryption of sensitive data in transit and at rest</li>
                <li>Secure access controls and authentication</li>
                <li>Regular security audits and updates</li>
                <li>Limited access to personal information on a need-to-know basis</li>
              </ul>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">6. Social Media Integration</h2>
              <p className="text-gray-700 mb-4">
                When you connect your social media accounts (such as Instagram):
              </p>
              <ul className="list-disc pl-6 mb-4 text-gray-700">
                <li>We only access the minimum permissions necessary for posting content</li>
                <li>We store access tokens securely and encrypted</li>
                <li>You can disconnect your accounts at any time</li>
                <li>We do not access or store your private messages or followers</li>
                <li>Posted content is subject to the respective social media platform's terms and privacy policies</li>
              </ul>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">7. Your Rights and Choices</h2>
              <p className="text-gray-700 mb-4">You have the following rights regarding your personal information:</p>
              <ul className="list-disc pl-6 mb-4 text-gray-700">
                <li><strong>Access:</strong> Request a copy of your personal information</li>
                <li><strong>Correction:</strong> Update or correct inaccurate information</li>
                <li><strong>Deletion:</strong> Request deletion of your account and associated data</li>
                <li><strong>Portability:</strong> Request your data in a portable format</li>
                <li><strong>Disconnect:</strong> Remove social media account connections at any time</li>
              </ul>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">8. Data Retention</h2>
              <p className="text-gray-700 mb-4">
                We retain your information for as long as necessary to provide our services and comply with legal obligations:
              </p>
              <ul className="list-disc pl-6 mb-4 text-gray-700">
                <li>Account information: Until you delete your account</li>
                <li>Content generation history: Up to 2 years for service improvement</li>
                <li>Social media tokens: Until you disconnect the account or tokens expire</li>
              </ul>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">9. International Data Transfers</h2>
              <p className="text-gray-700 mb-4">
                Our services are hosted in the United States. If you are accessing our services from outside the US, 
                please be aware that your information may be transferred to, stored, and processed in the US where our 
                servers are located and our central database is operated.
              </p>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">10. Children's Privacy</h2>
              <p className="text-gray-700 mb-4">
                Our services are not intended for children under 13 years of age. We do not knowingly collect 
                personal information from children under 13. If you become aware that a child has provided us with 
                personal information, please contact us immediately.
              </p>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">11. Changes to This Privacy Policy</h2>
              <p className="text-gray-700 mb-4">
                We may update this Privacy Policy from time to time. We will notify you of any changes by posting 
                the new Privacy Policy on this page and updating the "Effective Date" at the top. You are advised 
                to review this Privacy Policy periodically for any changes.
              </p>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">12. Contact Us</h2>
              <p className="text-gray-700 mb-4">
                If you have any questions about this Privacy Policy or our data practices, please contact us:
              </p>
              <div className="bg-gray-50 p-4 rounded-lg">
                <p className="text-gray-700 mb-2">
                  <strong>Email:</strong> privacy@zipterritorypro.com
                </p>
                <p className="text-gray-700 mb-2">
                  <strong>Address:</strong> ZIP Territory Pro Privacy Team<br />
                  [Your Business Address]<br />
                  [City, State, ZIP Code]
                </p>
                <p className="text-gray-700">
                  <strong>Phone:</strong> [Your Contact Phone Number]
                </p>
              </div>
            </section>

            <section className="mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">13. Third-Party Services</h2>
              <p className="text-gray-700 mb-4">
                Our service integrates with third-party platforms and services:
              </p>
              <ul className="list-disc pl-6 mb-4 text-gray-700">
                <li><strong>Instagram/Meta:</strong> Subject to Meta's Data Policy and Terms of Service</li>
                <li><strong>AI Content Generation:</strong> Content generation powered by OpenAI and other AI services</li>
                <li><strong>Analytics:</strong> We may use analytics services to understand usage patterns</li>
              </ul>
              <p className="text-gray-700">
                These third-party services have their own privacy policies, and we recommend reviewing them.
              </p>
            </section>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PrivacyPolicy;